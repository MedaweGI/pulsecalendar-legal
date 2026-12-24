#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pulse 2.5.0 (décembre 2026) : Fonctions, Nouveautés, presse, llms.txt, 34 langues.
Lancé une fois. Les phrases viennent de l'app (Localizable.strings), donc déjà traduites.
Les numéros de cache (DICT_V, ?v=) ont déjà été montés dans la même livraison."""
import json, re, html, subprocess, pathlib, sys, zipfile
R = pathlib.Path(__file__).resolve().parent.parent; APP = pathlib.Path.home()/"Developer/PulseCalendar/PulseCalendar"
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
def une(s, a, b): assert s.count(a) == 1, (s.count(a), a[:90]); return s.replace(a, b)
assert 'v="2.5.0"' not in rd("tools/build_changelog.py"), "déjà fait"
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
app = lambda l: "en" if l == "en-US" else {"zh": "zh-Hans"}.get(l, l)
S = {}
for l in set(map(app, D))|{"fr"}:
    S[l] = json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP/f"{l}.lproj/Localizable.strings")]))
colle = lambda l, *x: ("" if l.startswith(("ja","zh")) else " ").join(x)
k = lambda c: (lambda l: S[l][c])
n = lambda c: k("news25."+c)
deux = lambda x, y: (lambda l: colle(l, x(l), y(l)))
route = lambda l: S[l]["news25.route.d"].replace("%@", S[l]["travel.mode.home"])
PRO = "pro"
# (nom, marque, texte)
NEWS = [(k("askPulse.title"), "", n("ask.d")), (k("autopilot.title"), PRO, deux(n("auto.s"), n("auto.d"))),
 (k("pnSheet.brain.title"), "", n("brain.d")), (k("addEvent.travel.title"), "", route), (k("calendar.icon.title"), "", k("calendar.icon.hint")),
 (n("leave.t"), "", n("leave.s")), (k("profileVC.row.holidays"), "", n("hol.s")), (k("sportsUS.title"), "", n("sport.s")),
 (k("weatherAlert.a11y"), "", n("alert.s")), (n("zoom.t"), "iPhone · iPad", n("zoom.s")), (k("bulk.edit.title"), "", n("bulk.s")),
 (k("rem.tint.title"), "", n("tint.s")), (k("module.trips.title"), PRO, n("arrive.s")), (k("theme.name.blancEtEncre"), PRO, n("theme.s"))]
TITRE = n("brain.s")
ajout = 0
def dico(f):
    global ajout
    fr = f("fr")
    for l in D:
        if l == "en-US": continue   # même texte que « en », la page y retombe toute seule
        v = f(app(l)); assert v and not v.startswith("news25."), (l, fr)
        if fr not in D[l]: D[l][fr] = v; ajout += 1
    return fr
for x, _, y in NEWS: dico(x); dico(y)
dico(TITRE)
E = html.escape
def art(nom, p, dev="", pro=False, d=""):
    return (f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="1" data-dev="{d}"><h3><span class="af-name">{E(nom)}</span>'+('<span class="af-tag af-pro">Pro</span>' if pro else "")
            +(f'<span class="af-dev">{E(dev)}</span>' if dev else "")+f'<span class="af-tag af-new">Nouveau</span></h3><p>{E(p)}</p></article>')
f = rd("features/index.html").replace('<span class="af-tag af-new">Nouveau</span>', "").replace('data-new="1"', 'data-new=""')
def trouve(cat, nom):
    i = f.index(f'<section class="af-cat" id="{cat}"'); z = f.index("</section>", i)
    m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">'+re.escape(E(nom))+r'</span>.*?</article>', f[i:z], re.S); assert m, (cat, nom); return m[0], i+m.start()
def avant(cat, nom, neuf):
    global f; _, i = trouve(cat, nom); f = f[:i]+neuf+f[i:]
def change(cat, nom, texte, pro=False):
    global f; v, i = trouve(cat, nom); f = f[:i]+art(nom, texte, pro=pro)+f[i+len(v):]
F = lambda i: (NEWS[i][0]("fr"), NEWS[i][2]("fr"))
# cartes déjà là, dont le texte change
def vieux(cat, nom): v, _ = trouve(cat, nom); return html.unescape(re.search(r"<p>(.*?)</p>", v, re.S)[1])
def joint(cat, nom, neuf, devant):
    old = vieux(cat, nom)
    def t(l):
        o = old if l == "fr" else (D[LG[l]].get(old) or D["en"][old]); return colle(l, neuf(l), o) if devant else colle(l, o, neuf(l))
    return t
LG = {app(l): l for l in D if l != "en-US"}
for cat, nom, neuf, dev, pro in (("ia","Ask Pulse",n("ask.d"),True,False), ("organiser","Pulse Brain",n("brain.d"),True,False),
                                 ("rendez-vous","Modifier en masse",n("bulk.s"),False,False), ("modules","Voyages",n("arrive.s"),False,True)):
    change(cat, nom, dico(joint(cat, nom, neuf, dev)), pro)
avant("rendez-vous", "Itinéraire du vol", art(*F(3)))
avant("agenda", "Vacances scolaires de 25 pays", art(*F(6)))
avant("agenda", "Organisateur de ponts", art(*F(5)))
avant("agenda", "Météo sur tes journées", art(*F(8)))
avant("agenda", "Couleur des calendriers", art(*F(4)))
avant("agenda", "Mois lisible", art(*F(9), dev="iPhone · iPad"))
avant("agenda", "Chaîne", art(*F(7)))
avant("rappels", "Étiquettes", art(*F(11)))
avant("focus", "Mode Focus", art(*F(1), pro=True))
avant("themes", "Blanc et Noir", art(*F(13), pro=True))
for c in re.findall(r'<section class="af-cat" id="([^"]+)"', f):
    i = f.index(f'<section class="af-cat" id="{c}"'); q = f[i:f.index("</section>", i)].count('<article class="af-item"')
    f = re.sub(rf'(data-id="{c}"><span>[^<]*</span><span class="af-n">)\d+', rf'\g<1>{q}', f)
old = int(re.search(r'af-tally"><strong>(\d+)', f)[1]); tot = f.count('<article class="af-item"'); f = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', f)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', f)]
i = f.index('"itemListElement": [', f.index('"numberOfItems"')); z = f.index("\n  ]", i)+4
f = f[:i]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":p,"name":x} for p,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+f[z:]
wr("features/index.html", re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', f))
for l in D:
    k0 = f"Voir les {old} fonctions"
    if k0 in D[l]: D[l][f"Voir les {tot} fonctions"] = D[l].pop(k0).replace(str(old), str(tot))
wr("index.html", une(rd("index.html"), f"Voir les {old} fonctions", f"Voir les {tot} fonctions")); wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])
print("fonctions", old, "→", tot, "| textes ajoutés", ajout)
# Nouveautés
q = lambda x: json.dumps(x, ensure_ascii=False)
lignes = "".join(f'  ({q(x("fr"))}, {"PRO" if m == PRO else q(m)}, {q(y("fr"))}),\n' for x, m, y in NEWS)
wr("tools/build_changelog.py", une(rd("tools/build_changelog.py"), "V = [\n", f'V = [\n dict(v="2.5.0", iso="2026-12", date="Décembre 2026", dev="iPhone · iPad · Mac",\n  t={q(TITRE("fr"))}, img="brain", items=[\n{lignes} ]),\n'))
# Presse
PE = ("Ask Pulse becomes a conversation in bubbles, with a mascot that listens, thinks and answers. Pulse Autopilot, included in Pulse Pro, lets you choose how far it goes: it shows you, asks you, or does it. When a meeting runs over, it asks if you're done and rearranges the rest of your day, and you write your rules in your own words. "
      "Pulse Brain shows what clashes and a place for everything; tell it how you feel and it redoes your day. Tapping a place opens the map, every way to get there and when to leave. Each calendar can have its own icon, so work and personal events are told apart at a glance. "
      "Pulse also reminds you of a day to book before a long weekend, adds regional public holidays in Germany, Switzerland, Canada, Australia and the United Kingdom, school break dates for every US state, F1 podiums and final scores, and official weather alerts where Apple provides them.")
PF = ("Demande à Pulse devient une conversation en bulles, avec une mascotte qui écoute, réfléchit et répond. Pulse Autopilot, compris dans Pulse Pro, te laisse choisir jusqu'où il va : il te montre, il te demande ou il le fait. Quand une réunion déborde, il te demande si c'est fini et refait la suite de ta journée, et tu écris tes règles avec tes mots. "
      "Pulse Brain montre ce qui coince et une place pour chaque chose ; dis-lui comment tu vas et il refait ta journée. Toucher un lieu ouvre la carte, chaque moyen d'y aller et l'heure de départ. Chaque calendrier peut avoir son icône, pour distinguer le pro du perso d'un coup d'œil. "
      "Pulse rappelle aussi un jour à poser avant un pont, ajoute les jours fériés régionaux en Allemagne, en Suisse, au Canada, en Australie et au Royaume-Uni, des dates de vacances scolaires pour chaque État américain, le podium des courses de F1 et les scores des matchs terminés, et les alertes météo officielles là où Apple les propose.")
s = rd("press/index.html")
s = une(s, "<td>2.4.1, December 2026</td>", "<td>2.5.0, December 2026</td>"); s = une(s, "<td>2.4.1, décembre 2026</td>", "<td>2.5.0, décembre 2026</td>")
s = une(s, "<h2>New version &middot; 2.4.1</h2>", f'<h2>New version &middot; 2.5.0</h2>\n    <p class="lead"><strong>Pulse Calendar 2.5.0</strong> is about a day that sorts itself out in front of you. {E(PE, quote=False)}</p>\n    <h2>Version 2.4.1</h2>')
s = une(s, "<h2>Nouvelle version &middot; 2.4.1</h2>", f'<h2>Nouvelle version &middot; 2.5.0</h2>\n    <p class="lead"><strong>Pulse Calendar 2.5.0</strong>, c\'est une journée qui se range devant toi. {E(PF, quote=False)}</p>\n    <h2>Version 2.4.1</h2>')
s = re.sub(r"(press-release-(?:en|fr)\.md\?v=|press-kit\.zip\?v=)(\d+)", lambda m: m[1]+str(int(m[2])+1), s); wr("press/index.html", s)
for x, P, A, B in (("en", PE, "Version 2.4.1 brings ", "Version 2.4.1 brought "), ("fr", PF, "La version 2.4.1 apporte ", "La version 2.4.1 a apporté ")):
    m = une(rd(f"press/assets/press-release-{x}.md"), A, "§§"); assert m.count("2.4.1") == 2, m.count("2.4.1")
    m = m.replace("2.4.1", "2.5.0").replace("§§", ("Version 2.5.0: " if x == "en" else "Version 2.5.0 : ")+P+"\n\n"+B); wr(f"press/assets/press-release-{x}.md", m)
z = R/"press/pulsecalendar-press-kit.zip"; nz = z.with_suffix(".new")
with zipfile.ZipFile(z) as x, zipfile.ZipFile(nz, "w", zipfile.ZIP_DEFLATED) as y:
    for i in x.infolist(): y.writestr(i.filename, (R/"press/assets"/i.filename).read_bytes() if i.filename.endswith(".md") else x.read(i))
nz.replace(z)
s = rd("llms.txt"); L = "- New version 2.4.1 (December 2026)"
s = une(s, L, "- New version 2.5.0 (December 2026): "+PE.replace("\n", " ")+" A new light theme, White and Ink (Pulse Pro).\n- Version 2.4.1 (December 2026)")
s = s.replace(f"({old})", f"({tot})"); s = re.sub(rf"\b{old}( features)", rf"{tot}\1", s); wr("llms.txt", s)
subprocess.run([sys.executable, str(R/"tools/split_i18n.py")], check=True, stdout=subprocess.DEVNULL); subprocess.run([sys.executable, str(R/"tools/build_changelog.py")], check=True)
