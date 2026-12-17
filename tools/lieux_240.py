#!/usr/bin/env python3
"""Rubrique Lieux des Fonctions, image des widgets dans les Nouveautés et sur l'accueil (17/12/2026). Se relance sans doublon."""
import json, re, html, subprocess, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R/"tools"))
from lieux_phrases import FR, T
APP = pathlib.Path.home()/"Developer/PulseCalendar/PulseCalendar"
def raw(l): return json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP/f"{l}.lproj/Localizable.strings")]))
src = (R/"shared/i18n-data.js").read_text(encoding="utf-8"); a, b = src.index("{"), src.rindex("}")+1
D = json.loads(src[a:b]); clean = lambda s: s.replace("**","").strip()
def sans(t):  # « Analyse : plus un rond… » → « Plus un rond… » (le nom est déjà dans le titre)
    t = re.split(r"\s*[:：]\s*", clean(t), maxsplit=1)[1]; return t[0].upper()+t[1:]
F = raw("fr"); G = {l: raw(l) for l in D if l != "en-US"}
kinds = lambda S: " · ".join(S[f"places.stats.{k}"] for k in ("countries","cities","kinds"))
tv = {l: None for l in G}   # la phrase « télé » des notes de la 2.4.0, déjà traduite
X = {}; exec((pathlib.Path.home()/".pulse-signing/tr_240/phrases.py").read_text(encoding="utf-8"), X)
exec((pathlib.Path.home()/".pulse-signing/tr_240/phrases_150.py").read_text(encoding="utf-8"), X)  # filtre télé, sous-dossiers
# (nom, phrase)
I = [(lambda S: S["tab.insights"], "news.places.stats"), (kinds, 0), (lambda S: S["places.stats.top"], 1), (lambda S: S["places.period.next"], 2),
     (lambda S: S["common.filter"], 3), (lambda S: S["common.search"], 4), (lambda S: S["places.org.title"], 5), (lambda S: S["bulk.edit.title"], 6),
     (lambda S: S["event.watchedOnTV"], "tv"), (lambda S: "iPhone · iPad · Mac", 7)]
INTRO = "news.places.d"
new = 0
for l, S in G.items():
    P = {FR[i]: T[l][i] for i in range(9)}
    P[clean(F[INTRO])] = clean(S[INTRO])
    for n, k in I:
        if n(F) != "iPhone · iPad · Mac": P[n(F)] = n(S)
        if k == "news.places.stats": P[sans(F[k])] = sans(S[k])
        if k == "tv": P[X["P"]["fr"][3]] = X["P"][l][3]
    P[X["Q"]["fr"][0]] = X["Q"][l][0]; P[X["Q"]["fr"][1]] = X["Q"][l][1]
    P[F["notes.folder.newSub"]] = S["notes.folder.newSub"]; P[F["notes.title"]] = S["notes.title"]
    for k, v in P.items():
        if k in D[l] and D[l][k] != v:
            if l in ("en","de"): print("gardé :", l, k[:40], "|", D[l][k][:40], "|", v[:40])
            continue
        new += k not in D[l]; D[l][k] = v
print("phrases ajoutées", new)
E = lambda x: html.escape(x)
p = R/"features/index.html"; s = p.read_text(encoding="utf-8")
if 'id="lieux"' not in s:
    s = re.sub(r'<article class="af-item"[^>]*><h3><span class="af-name">Lieux</span>.*?</article>', "", s, count=1)
    arts = "".join(f'<article class="af-item" data-pro="1" data-new="1" data-dev=""><h3><span class="af-name">{E(n(F))}</span><span class="af-tag af-pro">Pro</span><span class="af-tag af-new">Nouveau</span></h3>'
                   f'<p>{E(sans(F[k]) if k=="news.places.stats" else X["P"]["fr"][3] if k=="tv" else FR[k])}</p></article>' for n, k in I)
    sec = (f'<section class="af-cat" id="lieux" aria-labelledby="h-lieux"><div class="af-grid af-noart"><div><h2 id="h-lieux">Lieux</h2><p class="af-intro">{E(clean(F[INTRO]))}</p>'
           '<figure class="af-widgets af-lieux"><img class="screen-alpha" src="/assets/screens/lieux.webp?v=17" width="2080" height="1660" alt="" loading="lazy" decoding="async"/></figure>'
           f'<div class="af-list">{arts}</div></div></div></section>\n')
    i = s.index("</section>", s.index('<section class="af-cat" id="suivis"'))+10
    s = s[:i]+"\n"+sec.rstrip("\n")+s[i:]
    s = re.sub(r'(<li><a href="#suivis" data-id="suivis">.*?</a></li>)', r'\1<li><a href="#lieux" data-id="lieux"><span>Lieux</span><span class="af-n">10</span></a></li>', s, count=1)
s = s.replace("/assets/screens/widgets.jpg?v=16", "/assets/screens/widgetsdec.jpg?v=16")
tvp = "<p>"+E(X["P"]["fr"][3])+"</p>"
s = s.replace(tvp, f'<p><span>{E(X["Q"]["fr"][0])}</span> <span>{E(X["P"]["fr"][3])}</span></p>')
if E(F["notes.folder.newSub"]) not in s:
    i = s.index('</article>', s.index('<article class="af-item"', s.index('<section class="af-cat" id="notes"')))+10
    s = s[:i]+f'<article class="af-item" data-pro="" data-new="1" data-dev=""><h3><span class="af-name">{E(F["notes.folder.newSub"])}</span><span class="af-tag af-new">Nouveau</span></h3><p>{E(X["Q"]["fr"][1])}</p></article>'+s[i:]
for c in set(re.findall(r'<section class="af-cat" id="([^"]+)"', s)):
    i = s.index(f'<section class="af-cat" id="{c}"'); m = s[i:s.index("</section>", i)].count('<article class="af-item"')
    s = re.sub(rf'(data-id="{c}"><span>[^<]*</span><span class="af-n">)\d+', rf'\g<1>{m}', s)
old = int(re.search(r'af-tally"><strong>(\d+)', s)[1]); tot = s.count('<article class="af-item"')
s = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', s)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', s)]
k = s.index('"itemListElement": [', s.index('"numberOfItems"')); z = s.index("\n  ]", k)+4
s = s[:k]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":q,"name":x} for q,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+s[z:]
s = re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', s)
p.write_text(s, encoding="utf-8"); print("fonctions", old, "→", tot)
out = src[:a]+json.dumps(D,ensure_ascii=False,indent=1)+src[b:]
out = re.sub(r'"Voir les \d+ fonctions": "[^"]*"', lambda m: re.sub(rf"\b{old}\b", str(tot), m[0]), out)
(R/"shared/i18n-data.js").write_text(out, encoding="utf-8")
# Accueil
p = R/"index.html"; s = p.read_text(encoding="utf-8"); s = s.replace(f"Voir les {old} fonctions", f"Voir les {tot} fonctions")
if 'id="widgets"' not in s:
    sec = ('<!-- ===== WIDGETS ===== -->\n<section class="block" id="widgets">\n  <div class="reveal">\n    <span class="section-eyebrow">Widgets</span>\n'
           '    <h2 class="section-title">L\'essentiel sans ouvrir l\'app.</h2>\n  </div>\n'
           '  <figure class="home-widgets reveal"><img class="screen-alpha" src="/assets/screens/widgetsdec.webp?v=17" width="2368" height="1628" alt="" loading="lazy" decoding="async"/></figure>\n'
           '  <p class="families-more reveal"><a href="features/#widgets">Voir tous les widgets</a></p>\n</section>\n\n')
    i = s.index("<!-- ===== THEMES ===== -->"); s = s[:i]+sec+s[i:]
p.write_text(s, encoding="utf-8")
p = R/"llms.txt"; s = p.read_text(encoding="utf-8"); p.write_text(re.sub(rf"\({old}\)", f"({tot})", s), encoding="utf-8")
