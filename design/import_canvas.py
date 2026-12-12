#!/usr/bin/env python3
"""Přenese texty z Claude Design plátna (*.dc.html) do skutečných stránek webu.
Použití: python3 design/import_canvas.py <složka_s_dc_html>"""
import re, sys, os, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec=importlib.util.spec_from_file_location("bp",os.path.join(os.path.dirname(os.path.abspath(__file__)),"build_pages.py"))
bp=importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
SRC=sys.argv[1]
MAP={'Main':'osobni-trener-brno','Posilovna':'posilovna-pro-zeny-brno','Prejidani':'prejidani-ze-stresu'}
TAG={p['slug']:p['tag'] for p in bp.pages}
def fix_links(m, slug):
    def rep(a):
        attrs, text = a.group(1), a.group(2)
        plain=re.sub(r'<[^>]+>','',text).strip()
        if 'href="#"' not in attrs: return a.group(0)
        if plain.startswith('Zarezervovat'): u=bp.tidy(slug)
        elif plain.startswith('WhatsApp'): u=bp.wa()
        elif plain.startswith('Zpět'): u='/'
        elif '@' in plain: u='mailto:'+plain
        else:
            u=next((f'/{s}/' for s,t in TAG.items() if t==plain), None)
            if u is None: return a.group(0)
        return f'<a{attrs.replace("href=\"#\"", f"href=\"{u}\"")}>{text}</a>'
    m=re.sub(r'<a([^>]*)>(.*?)</a>',rep,m,flags=re.S)
    m=m.replace('href="mailto:ondrej.libal43@gmail.com"','href="mailto:ondrej.libal43@gmail.com"')
    return m
for name,slug in MAP.items():
    s=open(os.path.join(SRC,name+'.dc.html'),encoding='utf8').read()
    main=re.search(r'<main>(.*)</main>',s,re.S).group(1)
    main=re.sub(r'<details[^>]*>','<details>',main)
    main=fix_links(main,slug)
    main=re.sub(r'<a ([^>]*href="mailto:[^"]*")',r'<a \1',main)
    faqs=re.findall(r'<details[^>]*><summary[^>]*>(.*?)</summary><p[^>]*>(.*?)</p></details>',main,re.S)
    clean=lambda t: html.unescape(re.sub(r'<[^>]+>','',t)).strip()
    faqs=[(clean(q),clean(a)) for q,a in faqs]
    p=[q for q in bp.pages if q['slug']==slug][0]
    h1=clean(re.search(r'<h1[^>]*>(.*?)</h1>',main,re.S).group(1))
    url=f"{bp.B}/{slug}/"
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"WebPage","@id":url,"url":url,"name":p['title'],"description":p['desc'],"inLanguage":"cs","author":{"@id":bp.B+"/#person"},"isPartOf":{"@id":bp.B+"/#website"}},
     {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ondra Líbal","item":bp.B+"/"},{"@type":"ListItem","position":2,"name":p['tag'],"item":url}]},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]}
    cta=bp.tidy(slug)
    E=bp.E
    page=f"""<!DOCTYPE html>
<html lang="cs">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-766LZ3M99Q"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-766LZ3M99Q');</script>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{E(p['title'])} | Ondra Líbal</title>
<meta name="description" content="{E(p['desc'])}" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="article" /><meta property="og:title" content="{E(p['title'])}" /><meta property="og:description" content="{E(p['desc'])}" /><meta property="og:url" content="{url}" />
<link rel="stylesheet" href="/assets/style.css" />
<link rel="stylesheet" href="/assets/pages.css" />
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<header class="site-header"><div class="header-inner"><a class="logo" href="/"><span class="logo-name">Ondra Líbal</span><span class="logo-sub">Osobní trenér se zelenými brýlemi 🙂</span></a>
<nav class="header-nav"><div class="header-nav-cz active"><a href="/#pribeh-cz">O mně</a><a href="/#nabidka-cz">Nabídka</a><a href="/#recenze-cz">Recenze</a><a href="{cta}" class="nav-cta">Rezervace</a></div></nav></div></header>
<div class="page"><main>{main}</main></div></body></html>"""
    d=os.path.join(bp.ROOT,slug); os.makedirs(d,exist_ok=True)
    open(d+"/index.html","w",encoding="utf8").write(page)
    print(slug,len(faqs),'FAQ',h1)
