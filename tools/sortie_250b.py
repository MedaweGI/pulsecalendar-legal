#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pulse 2.5.0, compléments du 27/12/2026 : Lieux, Fêtes religieuses, neuf pays. 34 langues. Lancé une fois.
Les phrases viennent des notes de version (déjà traduites) ; l'argument est leur fichier JSON."""
import json, re, html, subprocess, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
def une(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
assert "Fêtes religieuses" not in rd("tools/build_changelog.py"), "déjà fait"
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
NOTES = json.load(open(sys.argv[1], encoding="utf-8"))
ASC = {"en":"en-US","de":"de-DE","es":"es-ES","ar":"ar-SA","nl":"nl-NL","nb":"no","fr":"fr-FR"}
def lignes(l):
    blocs, cur = [], []
    for x in NOTES[ASC.get(l, l)].split("\n")+[""]:
        if x.startswith("- "): cur.append(x[2:])
        elif cur: blocs.append(cur); cur = []
    # Lieux, Fêtes religieuses, Neuf pays : juste avant « Premiers pas », dernière ligne du bloc « Et aussi ».
    out = [re.match(r"(.+?)\s?(?:: |：)(.+)", x).groups() for x in blocs[1][-4:-1]]
    return out
FR = lignes("fr"); assert [x[0] for x in FR] == ["Lieux", "Fêtes religieuses", "Neuf pays de plus"], FR
ajout = 0
for l in D:
    if l == "en-US": continue
    for (t, p), (t2, p2) in zip(FR, lignes(l)):
        for k, v in ((t, t2), (p, p2)):
            if k not in D[l]: D[l][k] = v; ajout += 1
    for k in [k for k in D[l] if "39 pays" in k]:
        v = D[l].pop(k); assert v.count("39") == 1, (l, v); D[l][k.replace("39 pays", "48 pays")] = v.replace("39", "48")
E = html.escape
def art(nom, p, pro=False):
    return (f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="1" data-dev=""><h3><span class="af-name">{E(nom)}</span>'+('<span class="af-tag af-pro">Pro</span>' if pro else "")
            +f'<span class="af-tag af-new">Nouveau</span></h3><p>{E(p)}</p></article>')
f = rd("features/index.html").replace("Jours fériés de 39 pays", "Jours fériés de 48 pays")
def avant(cat, nom, neuf):
    global f
    i = f.index(f'<section class="af-cat" id="{cat}"'); z = f.index("</section>", i)
    m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">'+re.escape(E(nom))+r'</span>', f[i:z]); assert m, (cat, nom)
    f = f[:i+m.start()]+neuf+f[i+m.start():]
avant("agenda", "Vacances scolaires de 25 pays", art(*FR[2]))
avant("agenda", "Calendriers hégirien et persan", art(*FR[1]))
avant("lieux", "À voir", art(*FR[0], pro=True))
for c in re.findall(r'<section class="af-cat" id="([^"]+)"', f):
    i = f.index(f'<section class="af-cat" id="{c}"'); q = f[i:f.index("</section>", i)].count('<article class="af-item"')
    f, n = re.subn(rf'(data-id="{c}"><span>.*?</span><span class="af-n">)\d+', rf'\g<1>{q}', f); assert n == 1, (c, n)
old = int(re.search(r'af-tally"><strong>(\d+)', f)[1]); tot = f.count('<article class="af-item"'); f = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', f)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', f)]
i = f.index('"itemListElement": [', f.index('"numberOfItems"')); z = f.index("\n  ]", i)+4
f = f[:i]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":p,"name":x} for p,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+f[z:]
wr("features/index.html", re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', f))
for l in D:
    k0 = f"Voir les {old} fonctions"
    if k0 in D[l]: D[l][f"Voir les {tot} fonctions"] = D[l].pop(k0).replace(str(old), str(tot))
h = une(rd("index.html"), f"Voir les {old} fonctions", f"Voir les {tot} fonctions")
wr("index.html", une(une(h, "jours fériés de 39 pays", "jours fériés de 48 pays"), "Public holidays for 39 countries", "Public holidays for 48 countries"))
wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])
q = lambda x: json.dumps(x, ensure_ascii=False)
s = rd("tools/build_changelog.py"); k = '  ("Blanc et Encre", PRO, "Un nouveau thème clair."),\n'
wr("tools/build_changelog.py", une(s, k, k+"".join(f'  ({q(t)}, {"PRO" if t == "Lieux" else q("")}, {q(p)}),\n' for t, p in FR)))
s = rd("llms.txt"); s = s.replace(f"({old})", f"({tot})"); s = re.sub(rf"\b{old}( features)", rf"{tot}\1", s); wr("llms.txt", s)
# numéros de cache
v = int(re.search(r'DICT_V = "(\d+)"', rd("shared/i18n.js"))[1])
for p in ("shared/i18n.js", "shared/i18n-boot.js"): wr(p, une(rd(p), f'DICT_V = "{v}"', f'DICT_V = "{v+1}"'))
pages = [p for p in R.rglob("*.html") if ".git" not in p.parts and re.search(rf"i18n(?:-boot)?\.js\?v={v}\b", p.read_text(encoding="utf-8"))]
for p in pages: p.write_text(re.sub(rf"(i18n(?:-boot)?\.js\?v=){v}\b", rf"\g<1>{v+1}", p.read_text(encoding="utf-8")), encoding="utf-8")
subprocess.run([sys.executable, str(R/"tools/split_i18n.py")], check=True, stdout=subprocess.DEVNULL); subprocess.run([sys.executable, str(R/"tools/build_changelog.py")], check=True)
print("fonctions", old, "→", tot, "| textes ajoutés", ajout, "| DICT_V", v+1, "| pages", len(pages))
