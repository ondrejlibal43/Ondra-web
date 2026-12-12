# Design systém vlidne.fitness

Vzhled nových stránek přebírá homepage. Sdílené styly jsou v `assets/style.css` (kopie CSS z index.html) a `assets/pages.css` (doplňky pro podstránky).

**Barvy:** pozadí `#FAFAF8`, text `#1a1a1a`, šedý text `#555`, akcent `#D85A30` (hover `#B84A22`), krémová karta `#F5F2ED`, teplá karta `#FEF3EE`, okraj `#E5E1DA`.
**Písmo:** systémové (-apple-system, Segoe UI, Roboto). Šířka obsahu 900 px.
**Komponenty:** `.section-tag` (malý oranžový štítek nad nadpisem), `.hero` + `.badge`, `.highlight-box` (citace v teplém boxu), `.grid2 > .card`, `.honest-list > .honest-item`, `.steps > .step`, `.pgrid.g3 > .pc` (ceník), `.metrics > .metric`, `.contact-box`, `.faq details`.
**Tón textu:** viz skill ondra-linkedin (scéna nebo číslo na začátku, krátké věty, „…", závorky, žádné „nejde o X, jde o Y").

Stránky generuje `design/build_pages.py` (`python3 design/build_pages.py`). Obsah je přímo v něm.
