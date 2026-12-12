#!/usr/bin/env python3
"""Generuje podstránky vlidne.fitness, sitemap.xml a llms.txt. Spuštění z kořene repa."""
import json, os, html
B="https://vlidne.fitness"
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E=html.escape
def tidy(slug): return f"https://tidycal.com/vlidnefitness?utm_source=web&utm_medium=cta&utm_campaign={slug}"
def wa(): return "https://wa.me/420731941722?text=" + "Ahoj%20Ondro%2C%20p%C3%AD%C5%A1u%20z%20webu"

def cards(items):
    return '<div class="grid2">'+"".join(f'<div class="card{" warm" if i%2 else ""}"><div class="icon">{ic}</div><h3>{E(t)}</h3><p>{E(p)}</p></div>' for i,(ic,t,p) in enumerate(items))+'</div>'
def honest(items):
    return '<div class="honest-list">'+"".join(f'<div class="honest-item"><div class="emoji">{ic}</div><div class="text">{t}</div></div>' for ic,t in items)+'</div>'
def steps(items):
    return '<div class="steps">'+"".join(f'<div class="step"><div class="step-num">{i}</div><div class="step-text">{t}</div></div>' for i,t in enumerate(items,1))+'</div>'
def quote(t): return f'<div class="highlight-box"><p>{t}</p></div>'
def sec(tag,h,body): return f'<section><div class="section-tag">{E(tag)}</div><h2>{E(h)}</h2>{body}</section>'
PRICES='''<div class="pgrid g3" style="margin-top:1.25rem">
<div class="pc hot"><div class="pfreq">Osobní tréninky · Brno</div><h4>BIG ONE FITNESS Club nebo Buddy Gym</h4><div class="pamount">650 Kč</div><div class="pper">/ trénink, min. 4× měsíčně</div></div>
<div class="pc"><div class="pfreq">Online coaching</div><h4>Individuální plán + WhatsApp 2× týdně</h4><div class="pamount">1 200 Kč</div><div class="pper">/ měsíc, kdekoliv v ČR</div></div>
<div class="pc"><div class="pfreq">Hybridní coaching</div><h4>Jednou měsíčně osobně v Brně, jinak online</h4><div class="pamount">1 500 Kč</div><div class="pper">/ měsíc</div></div></div>
<p style="font-size:13px;color:#888;margin-top:1rem">Úvodní setkání (60 minut, osobně nebo online) stojí 500 Kč. Platba probíhá dopředu podle zvolené varianty.</p>'''

pages=[
dict(slug="osobni-trener-brno",tag="Osobní trenér Brno",
 title="Osobní trenér Brno: ceník, kde trénujeme a jak to funguje",
 desc="Osobní trenér v Brně bez tlaku. Tréninky v BIG ONE FITNESS Club (Benešova 14) a v Bílovicích nad Svitavou, online po celé ČR. Cena od 650 Kč za trénink.",
 h1="Osobní trenér v Brně, který tě nechce usmažit, uvařit a upéct",
 lead="Jmenuju se Ondra a před pár lety jsem vážil 139 kg. Teď jsem trenér s certifikací od MŠMT. Nejsem ten nejhlasitější v gymu, ale jsem si jistý, že jsem jedním z nejempatičtějších.",
 body=lambda: "".join([
  sec("Pro koho to je","Ke mně chodí lidé, co nechtějí nic předvádět",
   quote("Cvičením se nehubne. Pořád to opakuju jak hlásná trouba.")+
   '<p>Původně jsem si myslel, že za mnou chodí lidé, co chtějí zhubnout. Pak jsem zjistil, že je spojuje něco jiného: potřebují hodinu, kdy nemusí myslet na práci, na očekávání okolí ani na to, co si o nich kdo myslí.</p><p>Zaměřuju se na sílu a svalovou hmotu. Žádné HIIT a vyždímání do ztracena. Proč? Protože když tě odrovnám, doma vyjíš špajz. Tam jsem byl.</p>'+
   honest([("🧠","Při cviku řešíš cvik. Zkus při wall situ myslet na nedořešený e-mail z práce. Nejde to 😅"),("🤝","Nikdo tě nesoudí a nic nemusíš stihnout"),("🍫","Jídlo nedemonizuju. Čokoláda ani chipsy nejsou problém, když se to dá dohromady s týdnem")])),
  sec("Kde trénujeme","Brno, Bílovice a online",
   cards([("📍","BIG ONE FITNESS Club","Benešova 14, Brno. Po–Pá 6:30–21:30, So–Ne 9:00–21:00."),("📍","Buddy Gym","Pod Nádražím 370, Bílovice nad Svitavou. Když bydlíš na severu od Brna, bude to pro tebe blíž."),("💻","Online","Individuální plán a WhatsApp 2× týdně. Funguje kdekoliv v ČR."),("🔄","Hybrid","Jednou měsíčně se potkáme osobně v Brně, jinak jedeme online.")])),
  sec("Ceník","Kolik stojí osobní trenér u mě",PRICES),
  sec("Jak to probíhá","Tři kroky, žádný tlak",
   steps(["<strong>Ozveš se</strong> a vybereš termín v mém kalendáři.","<strong>Úvodní setkání</strong> (60 minut, 500 Kč). Potřebuju tě trochu poznat, jakou cestu máš za sebou a jestli si lidsky sedneme. Bez závazků.","<strong>Začínáme.</strong> Vybereš si plán a já ti připravím individuální trénink."])),
  sec("Jak poznáme, že to funguje","Váhu klidně zapomeň",
   '<div class="metrics"><div class="metric"><div class="micon">💪</div><span>Zvedáme větší váhy</span></div><div class="metric"><div class="micon">👖</div><span>Potřebuješ menší oblečení</span></div><div class="metric"><div class="micon">🚶</div><span>Schody do práce už nejsou pain</span></div><div class="metric"><div class="micon">📊</div><span>InBody každé 3 měsíce</span></div></div>'),
 ]),
 faq=[("Kolik stojí osobní trenér v Brně?","U mě 650 Kč za trénink v Brně (minimálně 4× měsíčně). Online coaching je 1 200 Kč měsíčně, hybrid 1 500 Kč měsíčně. Úvodní setkání na 60 minut stojí 500 Kč."),
  ("Kde trénuješ?","V BIG ONE FITNESS Club na Benešově 14 v Brně a v Buddy Gymu v Bílovicích nad Svitavou. Online kdekoliv v ČR."),
  ("Musím mít nějakou kondici?","Ne. Začínáme tam, kde jsi dnes."),
  ("Dostanu jídelníček?","Jídelníčky nedávám. Pracujeme na návycích, abys mohla jíst, co máš ráda, a nebyl to další zdroj stresu."),
  ("Zhubnu s tebou?","Cvičením se nehubne a slibovat to nebudu. Zaměřuju se na sílu a svaly a pokrok měříme silou, oblečením, energií a InBody každé 3 měsíce.")]),

dict(slug="posilovna-pro-zeny-brno",tag="Posilovna pro ženy Brno",
 title="Posilovna pro ženy v Brně: jak začít, když se stydíš",
 desc="Stydíš se jít do posilovny nebo nevíš, kde začít? Osobní trénink pro ženy v Brně bez soudění. Ondra Líbal, BIG ONE FITNESS Club.",
 h1="Posilovna pro ženy v Brně: jak začít, když se tam bojíš jít",
 lead="Jako 139kilový jsem se do posilovny bál jít taky. Připadalo mi, že všichni vědí, co dělají, a já budu ten, na koho se budou dívat.",
 body=lambda: "".join([
  sec("Čeho se bojíš","Tohle slýchám pořád dokola",
   cards([("🙈","Že to nebudeš umět","Nevíš, jak se cvik dělá, a bude to vidět. Nebude. Na prvním tréninku nás nikdo nehodnotí."),("👀","Že tě někdo soudí","Většina lidí v gymu řeší sebe a svůj telefon. Pocit, že jsi středem pozornosti, je větší než realita."),("🪑","Že zabíráš místo","Stroj je tam k tomu, aby se na něm cvičilo. I pro tebe."),("😅","Že všichni už „v tom jsou“","A ty jako jediná ne. Já taky nezačínal jako kulturista.")])),
  sec("Jak to dělám já","První trénink není zkouška",
   '<p>Ukážu ti, kde co je, a zkusíme pár základních pohybů. Žádné závody, žádné měření postavy před zrcadlem. Chodíme v dobu, která ti vyhovuje, v tempu, které zvládáš.</p>'+
   quote("Better done than perfect. Půlka tréninku pořád vyhrává nad žádným.")+
   '<p>Po pár týdnech se stane jedna věc: přestaneš se rozhlížet. Soustředíš se na cvik a ostatní přestaneš vnímat. Člověk u dřepu moc nepřemýšlí nad tím, co si kdo myslí.</p>'),
  sec("Kde trénujeme","BIG ONE FITNESS Club, Benešova 14",
   honest([("📍","Brno, Benešova 14. Po–Pá 6:30–21:30, So–Ne 9:00–21:00"),("📍","Nebo Buddy Gym v Bílovicích nad Svitavou"),("💻","Nebo online, když zatím nechceš vůbec ven z domu")])+
   '<p style="margin-top:1rem">Ceník najdeš na stránce <a href="/osobni-trener-brno/" style="color:#D85A30;font-weight:600">Osobní trenér Brno</a>. Úvodní setkání (60 minut) stojí 500 Kč a k ničemu tě nezavazuje.</p>'),
 ]),
 faq=[("Jak začít cvičit v posilovně, když se stydím?","Nejjednodušší je jít poprvé s trenérem. Odpadne ti hádání, co dělat, a první hodina je hlavně o tom, abys se v gymu cítila normálně."),
  ("Můžu přijít, i když jsem nikdy necvičila?","Ano. Většina klientek začíná od nuly nebo po dlouhé pauze."),
  ("Je silový trénink vhodný pro ženy?","Ano. Zaměřuju se na sílu a svalovou hmotu a trénink přizpůsobuju tvé energii, zdraví a době, kterou máš."),
  ("Musím cvičit v BIG ONE FITNESS Club?","Ne. Trénuju i v Buddy Gymu v Bílovicích nad Svitavou a online.")]),

dict(slug="prejidani-ze-stresu",tag="Přejídání ze stresu",
 title="Přejídání ze stresu: zkušenost trenéra se záchvatovým přejídáním",
 desc="Přejídáš se ze stresu a pak je ti zle z viny? Trenér Ondra Líbal mluví o vlastním záchvatovém přejídání (PPP) a o tom, co mu pomáhá. Brno a online.",
 h1="Přejídání ze stresu: mám to taky a nestydím se za to",
 lead="Mám PPP, záchvatové přejídání. Jídlem jsem roky kompenzoval stres a psychickou bolest. Píšu to rovnou, protože o tom trenéři mlčí a lidé pak mají pocit, že to řeší sami.",
 body=lambda: "".join([
  sec("Co jsem pochopil","Přísné diety mi přejídání spíš přidávaly",
   honest([("🍽️","Hlad není známka odvahy. Když máš hlad, najez se."),("🍫","Špatné jídlo je jen zkažené nebo nepoživatelné. Zbytek je otázka množství."),("📉","Jeden špatný den nic nemění. Týdny drobných návyků ano."),("🧡","Buď na sebe vlídná. Pokud to jde, ať je další týden lepší.")])),
  sec("Co od mě čekat","Nejsem terapeut a nic neslibuju",
   '<p>Jídelníčky nedávám, ale pomůžu ti najít malé změny, které zvládneš i v týdnu, kdy se nic nedaří. Chceš počítat kalorie? Spočítáme je spolu a podíváme se na týdenní průměr, ne na jeden den. Nechceš? Taky to jde.</p>'+
   quote("Nejsem lékař ani psycholog. Když se přejídání opakuje a trápí tě, patří k tomu i odborník. Já jsem trenér vedle něj, ne místo něj.")+
   '<p>Věřím v tým: psycholog, diabetolog, nutriční specialista a trenér. Každý dělá tu část, na kterou má.</p>'),
  sec("Jak začít","První krok je malý",
   steps(["<strong>Úvodní setkání</strong> (60 minut, 500 Kč). Řekneš mi, jak to u tebe vypadá. Nic nemusíš vysvětlovat do detailu.","<strong>Silový trénink</strong> v tempu, které zvládneš. Hodina, kdy se soustředíš na cvik a hlava odpočívá.","<strong>Pokrok měříme</strong> silou, oblečením, energií a InBody každé 3 měsíce. Váha je až úplně poslední."])),
 ]),
 faq=[("Dá se zhubnout, když se přejídám?","Dá, ale pomalu a bez extrémů. Přísné omezování přejídání často zhoršuje. Pracujeme na pravidelnosti a vlídnosti k sobě."),
  ("Dostanu jídelníček nebo zakázané potraviny?","Ne. Žádné jídelníčky ani zakázané potraviny. Jíme, co máme rádi, a množství hlídáme v čase."),
  ("Je záchvatové přejídání nemoc?","Je to porucha příjmu potravy, kterou řeší odborníci (psycholog, psychiatr). Já jsem trenér a můžu být oporou vedle nich, ne místo nich.")]),
]

def build(p):
    url=f"{B}/{p['slug']}/"
    ld={"@context":"https://schema.org","@graph":[
     {"@type":"WebPage","@id":url,"url":url,"name":p['title'],"description":p['desc'],"inLanguage":"cs","author":{"@id":B+"/#person"},"isPartOf":{"@id":B+"/#website"}},
     {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ondra Líbal","item":B+"/"},{"@type":"ListItem","position":2,"name":p['tag'],"item":url}]},
     {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}]}
    faq="".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in p['faq'])
    pills="".join(f'<a href="/{o["slug"]}/">{E(o["tag"])}</a>' for o in pages if o['slug']!=p['slug'])
    cta=tidy(p['slug'])
    return f"""<!DOCTYPE html>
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
<div class="page"><main>
<div class="crumbs"><a href="/">Ondra Líbal</a> › {E(p['tag'])}</div>
<div class="badge">{E(p['tag'])}</div>
<h1>{E(p['h1'])}</h1>
<p class="lead">{E(p['lead'])}</p>
{p['body']()}
<section><div class="section-tag">Časté otázky</div><h2>Na co se ptáš nejčastěji</h2><div class="faq">{faq}</div></section>
<section><div class="contact-box" style="margin-top:0"><h3>Máš pocit, že jsme na stejné vlně?</h3><p>Úvodní setkání trvá 60 minut a nic tě k ničemu nezavazuje.</p>
<div class="contact-links"><a class="btn-primary" href="{cta}">Zarezervovat úvodní setkání →</a><a class="c-link" href="{wa()}">WhatsApp: 731 941 722</a><a class="c-link" href="mailto:ondrej.libal43@gmail.com">ondrej.libal43@gmail.com</a></div></div>
<div class="pills">{pills}<a href="/">Zpět na hlavní stránku</a></div></section>
<div class="footer">© 2026 Ondra Líbal · Osobní trenér · Brno</div>
</main></div></body></html>"""

for p in pages:
    d=os.path.join(ROOT,p['slug']); os.makedirs(d,exist_ok=True)
    open(d+"/index.html","w",encoding="utf8").write(build(p))
urls=[B+"/"]+[f"{B}/{p['slug']}/" for p in pages]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for i,u in enumerate(urls):
    sm+=f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-12</lastmod>\n    <priority>{'1.0' if i==0 else '0.8'}</priority>\n  </url>\n"
open(ROOT+"/sitemap.xml","w").write(sm+"</urlset>\n")
l="# Ondra Líbal – osobní trenér Brno\n\n> Silový trénink bez tlaku, empatický trenér. BIG ONE FITNESS Club, Benešova 14, Brno. Online po celé ČR.\n\n"+f"- [Domů]({B}/)\n"+"".join(f"- [{p['tag']}]({B}/{p['slug']}/): {p['desc']}\n" for p in pages)
open(ROOT+"/llms.txt","w",encoding="utf8").write(l)
