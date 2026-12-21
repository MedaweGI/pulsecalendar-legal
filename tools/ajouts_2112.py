#!/usr/bin/env python3
"""Ajouts de la 2.4.1 du 21/12/2026 (horaires décalés, Annuler, Mois, Suivi, vue de la rue) : Fonctions, Nouveautés, presse, llms.txt, 34 langues.
Lancé une fois, sur le site déjà en 2.4.1. Les phrases viennent de l'app (Localizable.strings)."""
import json, re, html, subprocess, pathlib, sys, zipfile
R = pathlib.Path(__file__).resolve().parent.parent; APP = pathlib.Path.home()/"Developer/PulseCalendar/PulseCalendar"
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
def une(s, a, b): assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
assert "Vue de la rue" not in rd("features/index.html"), "déjà fait"
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
S = {l: json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP/f"{l}.lproj/Localizable.strings")])) for l in [x for x in D if x != "en-US"]+["fr"]}
JOB = lambda l: S[l]["news.shifts.job"] + ("" if l in ("ja","zh") else " ") + S[l]["news.shifts.team"]
T = {"Annuler": lambda l: S[l]["button.undo"], S["fr"]["news.undo.d"]: lambda l: S[l]["news.undo.d"], S["fr"]["news.month.d"]: lambda l: S[l]["news.month.d"],
     S["fr"]["news.suivi.s"]: lambda l: S[l]["news.suivi.s"], "Vue de la rue": lambda l: S[l]["news.street.t"], S["fr"]["news.street.s"]: lambda l: S[l]["news.street.s"], JOB("fr"): JOB}
for l in D:
    for k, f in T.items():
        v = f("en" if l == "en-US" else l); assert v and not v.startswith("news."), (l, k)
        if l != "en-US" or "Conseil du jour" in D[l]: D[l].setdefault(k, v)
E = html.escape; F = S["fr"]
def art(n, p, dev="", pro=False, d=""):
    return (f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="1" data-dev="{d}"><h3><span class="af-name">{E(n)}</span>'+('<span class="af-tag af-pro">Pro</span>' if pro else "")
            +(f'<span class="af-dev">{E(dev)}</span>' if dev else "")+f'<span class="af-tag af-new">Nouveau</span></h3><p>{E(p)}</p></article>')
f = rd("features/index.html")
m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">Horaires décalés</span>.*?</article>', f, re.S); f = f.replace(m[0], art("Horaires décalés", JOB("fr"), pro=True), 1)
m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">Infos du lieu</span>.*?</article>', f, re.S)
f = une(f, m[0], art("Annuler", F["news.undo.d"])+art("Mois", F["news.month.d"], "iPhone")+art("Vue de la rue", F["news.street.s"])+m[0])
m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">Suivis sans limite</span>.*?</article>', f, re.S)
f = une(f, m[0], art("Suivi", F["news.suivi.s"])+m[0])
for c in re.findall(r'<section class="af-cat" id="([^"]+)"', f):
    i = f.index(f'<section class="af-cat" id="{c}"'); n = f[i:f.index("</section>", i)].count('<article class="af-item"')
    f = re.sub(rf'(data-id="{c}"><span>[^<]*</span><span class="af-n">)\d+', rf'\g<1>{n}', f)
old = int(re.search(r'af-tally"><strong>(\d+)', f)[1]); tot = f.count('<article class="af-item"'); f = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', f)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', f)]
k = f.index('"itemListElement": [', f.index('"numberOfItems"')); z = f.index("\n  ]", k)+4
f = f[:k]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":p,"name":x} for p,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+f[z:]
wr("features/index.html", re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', f)); print("fonctions", old, "→", tot)
for l in D:
    k0 = f"Voir les {old} fonctions"
    if k0 in D[l]: D[l][f"Voir les {tot} fonctions"] = D[l].pop(k0).replace(str(old), str(tot))
wr("index.html", une(rd("index.html"), f"Voir les {old} fonctions", f"Voir les {tot} fonctions")); wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])
# Nouveautés
c = rd("tools/build_changelog.py"); q = lambda x: json.dumps(x, ensure_ascii=False)
def avant(s, titre, lignes):
    j = s.rindex("\n", 0, s.index(f'  ("{titre}"', s.index('v="2.4.1"')))+1; return s[:j]+"".join(f"  ({q(n)}, {d}, {q(p)}),\n" for n,d,p in lignes)+s[j:]
c = avant(c, "Ta semaine qui arrive", [("Horaires décalés","PRO",JOB("fr")), ("Annuler",'""',F["news.undo.d"]), ("Mois",'"iPhone"',F["news.month.d"]), ("Suivi",'""',F["news.suivi.s"])])
c = avant(c, "Infos du lieu", [("Vue de la rue",'""',F["news.street.s"])]); wr("tools/build_changelog.py", c)
# Presse
PE = "Shift Work, included in Pulse Pro, starts from your job: hospital, fire service, factory or restaurant. Pulse sets up your rotations, or you paint your days yourself, and your team sees who's working and swaps a day in two taps. An event deleted by mistake can be undone, unless it has guests."
PF = "Horaires décalés, compris dans Pulse Pro, part maintenant de ton métier : hôpital, pompiers, usine ou restaurant. Pulse prépare tes rythmes, ou tu colories tes jours toi-même, et ton équipe voit qui travaille et échange un jour en deux touches. Un événement supprimé par erreur peut revenir, sauf s'il a des invités."
s = rd("press/index.html"); s = une(s, "It builds on 2.4.0,", E(PE, quote=False)+" It builds on 2.4.0,"); s = une(s, "Elle s'ajoute à la 2.4.0,", E(PF, quote=False)+" Elle s'ajoute à la 2.4.0,")
s = re.sub(r"(press-release-(?:en|fr)\.md\?v=|press-kit\.zip\?v=)(\d+)", lambda m: m[1]+str(int(m[2])+1), s); wr("press/index.html", s)
for n, x, an in (("en",PE,"It builds on 2.4.0,"),("fr",PF,"Elle s'ajoute à la 2.4.0,")):
    p = f"press/assets/press-release-{n}.md"; wr(p, une(rd(p), an, x+"\n\n"+an))
z = R/"press/pulsecalendar-press-kit.zip"; nz = z.with_suffix(".new")
with zipfile.ZipFile(z) as x, zipfile.ZipFile(nz, "w", zipfile.ZIP_DEFLATED) as y:
    for i in x.infolist(): y.writestr(i.filename, (R/"press/assets"/i.filename).read_bytes() if i.filename.endswith(".md") else x.read(i))
nz.replace(z)
s = rd("llms.txt"); s = une(s, " Talk to Pulse: a voice conversation", " Shift Work (Pulse Pro) starts from your job (hospital, fire service, factory, restaurant), lets you paint your days, and shows your team who's working, with swaps in two taps, free for invited people. A deleted event can be undone for 5 seconds to 1 minute, unless it has guests. On iPhone the month shrinks week by week. Street view from Apple Maps opens from the event where available. Talk to Pulse: a voice conversation")
s = s.replace(f"({old})", f"({tot})"); s = re.sub(rf"\b{old}( features)", rf"{tot}\1", s); wr("llms.txt", s)
# caches
for p in ("shared/i18n.js", "shared/i18n-boot.js"):
    s, n = re.subn(r'(DICT_V = ")(\d+)', lambda m: m[1]+str(int(m[2])+1), rd(p)); assert n == 1; wr(p, s)
for h in R.rglob("*.html"):
    if ".git" in h.parts: continue
    s = h.read_text(encoding="utf-8"); t = re.sub(r'(i18n(?:-boot)?\.js\?v=(?:apple)?)(\d+)', lambda m: m[1]+str(int(m[2])+1), s)
    if t != s: h.write_text(t, encoding="utf-8")
subprocess.run([sys.executable, str(R/"tools/split_i18n.py")], check=True, stdout=subprocess.DEVNULL); subprocess.run([sys.executable, str(R/"tools/build_changelog.py")], check=True)
