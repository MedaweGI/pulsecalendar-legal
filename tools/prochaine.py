#!/usr/bin/env python3
"""Version qui suit la 2.4.0 : nouveautés, fonctions, accueil, presse, llms.txt et confidentialité, en 34 langues.
Une seule exécution, sur les pages de la 2.4.0 :  python3 tools/prochaine.py 2.4.1 2026-12      (date pas encore connue)
                                                  python3 tools/prochaine.py 2.4.1 2027-01-12   (jour de la sortie)
Pour changer le numéro ou la date, le jour venu : tools/sortie.sh <version> <jour>  (repart des pages en ligne, puis relance ceci).
Les noms viennent de l'app, déjà traduits ; les phrases sont dans prochaine_phrases_1/2/3.py."""
import json, re, html, subprocess, pathlib, sys, zipfile
VER, ISO = sys.argv[1], sys.argv[2]
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R/"tools"))
from prochaine_ia import IA
import prochaine_phrases_1 as A1, prochaine_phrases_2 as A2, prochaine_phrases_3 as A3
FR, T = A1.FR, {**A1.T, **A2.T, **A3.T}
ROOT = pathlib.Path.home()/"Developer/PulseCalendar"; APP = ROOT/"PulseCalendar"
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
assert f'v="{VER}"' not in rd("tools/build_changelog.py"), "déjà fait : passer par tools/sortie.sh"
def strings(p): return json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(p)]))
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
LANGS = [l for l in D if l != "en-US"]; assert set(LANGS) == set(T) and all(len(T[l]) == len(FR) for l in T)

# ---- noms et phrases pris dans l'app
def wl10n(p):
    out, l = {}, None
    for line in open(p, encoding="utf-8"):
        m = re.match(r'\s*private static let (\w+): \[String: String\] = \[', line)
        if m: l = {"zhHant":"zh-Hant","zh":"zh-Hans","pt":"pt-BR"}.get(m[1], m[1]); out[l] = {}
        if l:
            for k, v in re.findall(r'"widget\.([a-zA-Z0-9_.]+)"\s*:\s*"((?:[^"\\]|\\.)*)"', line): out[l][k] = v.replace('\\"', '"')
    return out
WL = wl10n(ROOT/"PulseWidget/WidgetL10n.swift")
def words(l):
    S = {**strings(APP/f"{l}.lproj/Localizable.strings"), **{"w."+k: v for k, v in strings(ROOT/f"PulseCalendarWatch/{l}.lproj/Localizable.strings").items()}}
    W = {**WL.get("pt-BR", {}), **WL.get(l, {})} if l == "pt-PT" else WL[l]
    for k in ("places.name","places.desc","trip.name","trip.desc"): S["wg."+k] = re.sub(r"^Pulse\s*[·•:]\s*", "", W[k]).strip()
    S["voix"] = S["news.voice.s"]+("" if l in ("ja","zh-Hans","zh-Hant") else " ")+S["news.voice.w"]
    return S
F = words("fr"); G = {l: words(l) for l in LANGS}
G["pt-PT"].update({"wg.places.name":"O meu mapa","wg.places.desc":"Os locais onde vais, num mapa a sério. Tu escolhes o período e a categoria.",   # l'app n'a que le brésilien pour ses widgets
                   "wg.trip.name":"Próxima viagem","wg.trip.desc":"Quantos dias faltam para partires, as tuas datas e a diferença horária."})
# (nom : clé de l'app ou rang dans FR ; phrase : idem ; étiquette ; rubrique des Fonctions ; dans les Nouveautés)
PRO, DESK, WATCH = "pro", "iPad · Mac", "Apple Watch"
I = [(1, 2, "", "ia", 1), (3, 4, "", "ia", 1), ("voice.start", "voix", "", "ia", 1), ("assistant.memory.title", 5, "", "ia", 1), (6, 7, DESK, "appareils", 1),
     ("insights.ahead.title", 8, PRO, "analyses", 1), ("insights.yearAgo.title", 9, "", "analyses", 1),
     ("places.wish", 10, PRO, "lieux", 1), ("places.day", 11, PRO, "lieux", 1), ("wishlist.title", "wishlist.intro", PRO, "lieux", 1),
     ("places.globe", 12, PRO, "lieux", 1), ("=Voyages", 14, PRO, "lieux", 1),
     ("wg.places.name", "wg.places.desc", PRO, "widgets", 1), ("wg.trip.name", "wg.trip.desc", PRO, "widgets", 1),
     (16, 17, "", "rendez-vous", 1), ("tv.channel", 19, "", "agenda", 1), ("travel.flight.route", 20, "", "rendez-vous", 1),
     (22, 23, "", "rendez-vous", 0), ("w.watch.week.title", 21, WATCH, "appareils", 1),
     ("places.org.new", 18, PRO, "lieux", 0), (15, "places.share.hint", PRO, "lieux", 0)]
def val(x, l):
    if isinstance(x, int): return FR[x] if l == "fr" else T[l][x]
    if x[0] == "=": return x[1:] if l == "fr" else D[l][x[1:]]
    v = (F if l == "fr" else G[l])[x]; assert v and v != x, (l, x); return v.strip()

# ---- dictionnaire
def jour(l):
    y, m, *d = ISO.split("-"); x = {"fr":"Décembre 2026"}.get(l)
    ref = dict(D[l]) if l != "fr" else {}
    if not d:
        assert ISO == "2026-12", "mois sans jour : prévu pour décembre 2026 seulement"; return x or ref["Décembre 2026"]
    js = f'process.stdout.write(new Intl.DateTimeFormat({json.dumps(l if l!="ar" else "ar-EG-u-nu-latn")},{{dateStyle:"long",calendar:"gregory",timeZone:"UTC"}}).format(new Date(Date.UTC({y},{int(m)}-1,{int(d[0])}))))'
    return re.sub(r"\s[гр]\.$", "", subprocess.check_output(["node","-e",js], text=True).strip()).replace("ค.ศ. ", "")
QUAND = jour("fr"); new = 0
for l in LANGS:
    P = {FR[0]: T[l][0], FR[4]: T[l][4], IA['fr']: IA[l], QUAND: jour(l)}
    for n, k, *_ in I: P[val(n,"fr")] = val(n,l); P[val(k,"fr")] = val(k,l)
    for k, v in P.items():
        if k in D[l]:
            if D[l][k] != v: print("déjà traduit, gardé :", l, "|", k[:40], "|", D[l][k][:40], "|", v[:40])
            continue
        D[l][k] = v; new += 1
print("phrases ajoutées", new, "soit", new//len(LANGS), "par langue")

def joli(t): return re.sub(r"(\d) h\b", "\\1\u00a0h", t.replace("« ", "«\u00a0").replace(" »", "\u00a0»"))   # rien ne part seul à la ligne ; la traduction ignore la différence
# ---- Nouveautés
s = rd("tools/build_changelog.py"); q = lambda x: json.dumps(x, ensure_ascii=False)
it = "\n".join(f'  ({q(val(n,"fr"))}, {"PRO" if t==PRO else q(t)}, {q(joli(val(k,"fr")))}),' for n,k,t,_,c in I if c)
s = s.replace("V = [\n", f'V = [\n dict(v="{VER}", iso="{ISO}", date={q(QUAND)}, dev="iPhone · iPad · Mac · Apple Watch",\n  t={q(FR[0])}, img="assistant", items=[\n{it}\n ]),\n', 1)
wr("tools/build_changelog.py", s)

# ---- Fonctions : « Nouveau » ne désigne plus que cette version
E = html.escape; s = rd("features/index.html")
s = s.replace('<span class="af-tag af-new">Nouveau</span>', "").replace('data-new="1"', 'data-new=""')
for n, k, t, c, _ in reversed(I):
    dev = {DESK:"desk", WATCH:"watch"}.get(t, ""); ou = "Écran d'accueil" if c == "widgets" else t if dev else ""
    art = (f'<article class="af-item" data-pro="{"1" if t==PRO else ""}" data-new="1" data-dev="{dev}"><h3><span class="af-name">{E(val(n,"fr"))}</span>'
           + (f'<span class="af-dev">{E(ou)}</span>' if ou else "") + ('<span class="af-tag af-pro">Pro</span>' if t==PRO else "")
           + f'<span class="af-tag af-new">Nouveau</span></h3><p>{E(joli(val(k,"fr")))}</p></article>')
    i = s.index(f'<section class="af-cat" id="{c}"'); j = s.index('<div class="af-list">', i)+len('<div class="af-list">'); s = s[:j]+art+s[j:]
assert s.count("/assets/screens/askpulse.jpg?v=16") == 1; s = s.replace("/assets/screens/askpulse.jpg?v=16", "/assets/screens/assistant.jpg?v=16")
for c in set(re.findall(r'<section class="af-cat" id="([^"]+)"', s)):
    i = s.index(f'<section class="af-cat" id="{c}"'); m = s[i:s.index("</section>", i)].count('<article class="af-item"')
    s = re.sub(rf'(data-id="{c}"><span>[^<]*</span><span class="af-n">)\d+', rf'\g<1>{m}', s)
old = int(re.search(r'af-tally"><strong>(\d+)', s)[1]); tot = s.count('<article class="af-item"'); s = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', s)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', s)]
k = s.index('"itemListElement": [', s.index('"numberOfItems"')); z = s.index("\n  ]", k)+4
s = s[:k]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":p,"name":x} for p,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+s[z:]
s = re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', s); wr("features/index.html", s); print("fonctions", old, "→", tot)
for l in D:
    k0 = f"Voir les {old} fonctions"
    if k0 in D[l]: D[l][f"Voir les {tot} fonctions"] = re.sub(r"\d{3}", str(tot), D[l].pop(k0))   # le japonais disait encore 182
wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])

# ---- Accueil : l'assistant, premier téléphone de « D'autres fonctions » (neuf : la dernière ligne est centrée)
s = rd("index.html"); s = s.replace(f"Voir les {old} fonctions", f"Voir les {tot} fonctions")
s, n = re.subn(r"(shared/home\.css\?v=apple|src/PhoneFrame\.js\?v=apple)(\d+)", lambda m: m[1]+str(int(m[2])+1), s); assert n == 2, n; wr("index.html", s)
for f, src_ in (("src/PhoneFrame.jsx", "'/assets/screens/assistant.jpg?v=15'"), ("src/PhoneFrame.js", 'PCSrc("assistant")')):
    s = rd(f); a = "const GALLERY_FEATURES = [\n"; assert s.count(a) == 1
    s = s.replace(a, a + f"  {{\n    eyebrow: \"Ask Pulse\",\n    title: {json.dumps(FR[0], ensure_ascii=False)},\n    desc: {json.dumps(FR[4], ensure_ascii=False)},\n    note: {json.dumps(IA['fr'], ensure_ascii=False)},\n    img: {src_}\n  }},\n")
    if f.endswith("x"): a = "              <p>{feat.desc}</p>\n"; b = a + "              {feat.note && <p className=\"gallery-note\">{feat.note}</p>}\n"
    else: a = 'React.createElement("p", null, feat.desc)'; b = a + ', feat.note && /* @__PURE__ */ React.createElement("p", { className: "gallery-note" }, feat.note)'
    assert s.count(a) == 1, (f, s.count(a)); wr(f, s.replace(a, b))
s = rd("shared/home.css")
for a, b in ((".gallery-track { display: grid; grid-template-columns: repeat(5, 1fr); gap: 28px; align-items: start; }",
              ".gallery-track { --n: 5; --g: 28px; display: flex; flex-wrap: wrap; justify-content: center; gap: var(--g); align-items: flex-start; }"),
             (".gallery-card { display: flex;", ".gallery-card { flex: 0 0 calc((100% - (var(--n) - 1) * var(--g)) / var(--n) - .1px); min-width: 0; display: flex;"),
             ("{ .gallery-track { grid-template-columns: repeat(3, 1fr); gap: 40px; } }", "{ .gallery-track { --n: 3; --g: 40px; } }"),
             (".gallery-track { grid-template-columns: 1fr; gap: 50px; }", ".gallery-track { --n: 1; --g: 50px; }"),
             (".gallery-meta p { font-size: 13.5px; color: var(--text-2); line-height: 1.5; }", ".gallery-meta p { font-size: 13.5px; color: var(--text-2); line-height: 1.5; }\n  .gallery-meta .gallery-note { font-size: 12px; margin-top: 8px; }")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
wr("shared/home.css", s)

# ---- Presse, en anglais et en français
PE = ["brings an assistant that knows your calendar. Once a day at most, Pulse tells you about a trip that won't fit between two appointments, or two events at the same time, and suggests a fix. Ask Pulse to organize or move something: it also checks your reminders, notes and contacts, then shows you its plan, and nothing changes until you agree. You can also talk to it: Pulse answers out loud and reads you your day. You can read and erase what Pulse knows about you. It runs on Apple's models only, on your device or on Private Cloud Compute, and needs a device and a language that support Apple Intelligence.",
 "Places, included in Pulse Pro, now covers where you want to go as well as where you've been: a list of places to visit, a day planned neighborhood by neighborhood, a list shared with someone else, and a globe with your countries and flights. New widgets show your places and your next trip, or let you talk to Pulse in one tap. The Advice tab points out your busiest day ahead and what comes back every year. On Apple Watch, a Week view joins Today and Month.",
 "It builds on 2.4.0, which brought Places, the addresses of your past appointments on a map."]
PF = ["apporte un assistant qui connaît ton agenda. Une fois par jour au plus, Pulse te signale un trajet qui ne tient pas entre deux rendez-vous, ou deux rendez-vous en même temps, et propose une solution. Demande-lui d'organiser ou de décaler : il regarde aussi tes rappels, tes notes et tes contacts, te montre son plan, et rien ne change avant ton accord. Tu peux aussi lui parler : Pulse te répond à voix haute et te lit ta journée. Tu peux lire et effacer ce que Pulse sait de toi. Il n'utilise que les modèles d'Apple, sur ton appareil ou sur Private Cloud Compute, et demande un appareil et une langue pris en charge par Apple Intelligence.",
 "Lieux, compris dans Pulse Pro, parle maintenant aussi des endroits où tu veux aller : une liste de lieux à voir, une journée organisée quartier par quartier, une liste à deux, et un globe avec tes pays et tes vols. De nouveaux widgets montrent tes lieux et ton prochain voyage, ou te laissent parler à Pulse d'un geste. Dans Conseils, Pulse repère ta plus grosse journée à venir et ce qui revient chaque année. Sur Apple Watch, une vue Semaine rejoint l'accueil et le Mois.",
 "Elle s'ajoute à la 2.4.0, qui a apporté Lieux, les adresses de tes rendez-vous passés sur une carte."]
MOIS = {"01":("January","janvier"),"02":("February","février"),"03":("March","mars"),"04":("April","avril"),"12":("December","décembre")}
me, mf = (f"{m} {ISO[:4]}" for m in MOIS[ISO[5:7]]); P = R/"press/assets"
def md(f, X, lead, stop, avant, apres):
    p = P/f; s = p.read_text(encoding="utf-8"); i, j = s.index(lead), s.index(stop)
    t = s[:i].replace("2.4.0", VER).replace(avant, apres); t = t.replace("December 2026", me).replace("décembre 2026", mf)
    p.write_text(t + lead.rsplit("2.4.0", 1)[0] + VER + " " + "\n\n".join(X) + "\n\n" + s[j:], encoding="utf-8")
md("press-release-en.md", PE, "Version 2.4.0 brings", "### What Pulse does", "", "")
md("press-release-fr.md", PF, "La version 2.4.0 apporte", "### Ce que fait Pulse", "", "")
FICHE = {"en": [("- **Ask Pulse:** talk to your calendar in plain words, with Apple's AI.",
  "- **Ask Pulse, an assistant that knows your calendar:** ask it to organize or move something, it shows you its plan, and nothing changes until you agree. Type or talk: it can answer out loud. At most one tip a day. Apple's models only; needs a device and a language that support Apple Intelligence.\n- **Places (Pulse Pro):** the addresses of your appointments on a map, the places you want to visit, a day planned by neighborhood, and a globe with your countries and flights.")],
 "fr": [("- **Ask Pulse :** parle à ton agenda en langage naturel, avec l'IA d'Apple.",
  "- **Ask Pulse, un assistant qui connaît ton agenda :** demande-lui d'organiser ou de décaler, il te montre son plan et rien ne change avant ton accord. Écris ou parle : il peut répondre à voix haute. Un seul conseil par jour. Uniquement les modèles d'Apple ; il faut un appareil et une langue pris en charge par Apple Intelligence.\n- **Lieux (Pulse Pro) :** les adresses de tes rendez-vous sur une carte, les endroits où tu veux aller, une journée organisée par quartier, et un globe avec tes pays et tes vols.")]}
CARTES = [("Talk to your calendar in plain words. It runs on Apple's AI, on your iPhone or on Private Cloud Compute for longer requests, and nothing is kept.",
  "Ask it to organize or move something: it shows you its plan, and nothing changes until you agree. It runs on Apple's AI, on your device or on Private Cloud Compute, and nothing is kept. Needs a device and a language that support Apple Intelligence."),
 ("Parle à ton agenda en langage naturel. Tout passe par l'IA d'Apple, sur ton iPhone ou sur Private Cloud Compute pour les demandes longues, sans rien conserver.",
  "Demande-lui d'organiser ou de décaler : il te montre son plan, et rien ne change avant ton accord. Tout passe par l'IA d'Apple, sur ton appareil ou sur Private Cloud Compute, sans rien conserver. Il faut un appareil et une langue pris en charge par Apple Intelligence.")]
for f in ("fact-sheet-en.md","fact-sheet-fr.md"):
    p = P/f; s = p.read_text(encoding="utf-8"); assert s.count("2.4.0") == 1
    s = s.replace("2.4.0, December 2026", f"{VER}, {me}").replace("2.4.0, décembre 2026", f"{VER}, {mf}")
    for a, b in FICHE[f[-5:-3]]: assert s.count(a) == 1, a; s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
s = rd("press/index.html")
for X, av, when in ((PE,"December 2026.",me), (PF,"Décembre 2026.",mf[0].upper()+mf[1:])):
    s, n = re.subn(r'<p class="lead"><strong>Pulse Calendar 2\.4\.0</strong>.*?<em>'+re.escape(av)+'</em></p>', lambda m: f'<p class="lead"><strong>Pulse Calendar {VER}</strong> '+E(" ".join(X), quote=False)+f' <em>{when}.</em></p>', s, flags=re.S); assert n == 1
s = s.replace("<td>2.4.0, December 2026", f"<td>{VER}, {me}").replace("<td>2.4.0, décembre 2026", f"<td>{VER}, {mf}").replace("version &middot; 2.4.0", f"version &middot; {VER}")
for a, b in CARTES: assert s.count(a) == 1, a; s = s.replace(a, b)
s = re.sub(r"(08-ask-pulse\.jpg\?v=)(\d+)", lambda m: m[1]+str(int(m[2])+1), s)
s = re.sub(r"((?:press-release|fact-sheet)-(?:en|fr)\.md\?v=|press-kit\.zip\?v=)(\d+)", lambda m: m[1]+str(int(m[2])+1), s); wr("press/index.html", s)
for x in (R/"tools/presse").glob("*.jpg"): (P/"screenshots"/x.name).write_bytes(x.read_bytes())   # l'assistant, en anglais et en français
z = R/"press/pulsecalendar-press-kit.zip"; nz = z.with_suffix(".new")
with zipfile.ZipFile(z) as x, zipfile.ZipFile(nz, "w", zipfile.ZIP_DEFLATED) as y:
    for i in x.infolist(): y.writestr(i.filename, (P/i.filename).read_bytes() if i.filename.endswith(".md") or "08-ask-pulse" in i.filename else x.read(i))
    if "screenshots/08-ask-pulse-fr.jpg" not in x.namelist(): y.write(P/"screenshots/08-ask-pulse-fr.jpg", "screenshots/08-ask-pulse-fr.jpg")
nz.replace(z)

# ---- llms.txt
s = rd("llms.txt"); o = "- New version 2.4.0 (December 2026)"; assert s.count(o) == 1
s = s.replace(o, f"- New version {VER} ({me}): an assistant that knows your calendar, on Apple's models only: at most one tip a day (not enough travel time, two events at once), plans you approve before anything changes, answers that also draw on your reminders, notes and contacts, and a page where you read and erase what Pulse knows about you (Health is off by default); on iPad and Mac it opens in a column on the right. Insights shows your busiest day ahead (Pulse Pro) and what comes back every year. Places (Pulse Pro) adds a list of places to visit, a day planned by neighborhood, lists for two, a globe, stays grouped by destination with flight paths, and two widgets (My map, Next trip). Talk to Pulse: a voice conversation that answers out loud and reads your day, with a widget for the Home Screen and the Lock Screen. Also: phone number and website of a restaurant or museum in the event, TV channel with its logo, flight route you can change or read from a photo of the ticket, a warning before deleting an event with guests, and a Week view on Apple Watch.\n- Version 2.4.0 (December 2026)")
s = s.replace(f"({old})", f"({tot})"); s = re.sub(rf"\b{old}( features)", rf"{tot}\1", s); wr("llms.txt", s)

# ---- Confidentialité : même texte dans les deux pages
jf, je = jour("fr"), jour("en")
for p in ("privacy/index.html", "privacy.html"):
    s = rd(p)
    for o, n in (
     ("Dernière mise à jour : 20 novembre 2026", "Dernière mise à jour : "+jf[0].lower()+jf[1:]), ("Last updated: November 20, 2026", "Last updated: "+je),
     ("(questions sur ton agenda, documents de plusieurs pages,", "(questions sur ton agenda, plans de l'assistant, documents de plusieurs pages,"),
     ("(questions about your calendar, multi-page documents,", "(questions about your calendar, assistant plans, multi-page documents,"),
     ("    <tr><td>Les calculs de Pulse Brain et d'Ask Pulse</td>", "    <tr><td>Ce que lit l'assistant pour te répondre : agenda, rappels, notes non verrouillées, contacts, lieux et trajets</td><td>Lu sur ton appareil au moment de ta demande, et seulement ce que tu laisses activé dans « Ce que Pulse sait de toi ». Pour une demande longue, la partie utile passe par Private Cloud Compute d'Apple, sans conservation. Jamais sur nos serveurs.</td></tr>\n"
      "    <tr><td>Ton sommeil et tes pas (Apple Santé), si tu l'autorises</td><td>Lus sur ton iPhone. Un résumé est gardé dans ton iCloud privé pour s'afficher sur ton iPad et ton Mac. L'assistant ne l'utilise que si tu actives Santé, désactivé au départ. Jamais sur nos serveurs, jamais pour de la publicité.</td></tr>\n"
      "    <tr><td>Tes règles et ce que Pulse retient de tes habitudes</td><td>Sur ton appareil, et dans ton iCloud privé si tu actives « Sauvegarder sur iCloud ». « Tout oublier » les efface.</td></tr>\n"
      "    <tr><td>Tes listes à deux : lieux, cœurs, prénoms et moments libres</td><td>Dans iCloud, partagées seulement avec la personne que tu invites. Elle ne voit jamais le contenu de ton agenda. Jamais sur nos serveurs.</td></tr>\n    <tr><td>Ta voix, quand tu parles à Pulse</td><td>Transcrite par la reconnaissance vocale d'Apple, sur ton appareil quand c'est possible, sinon par le service d'Apple. Le son n'est pas enregistré. Jamais sur nos serveurs.</td></tr>\n    <tr><td>Les calculs de Pulse Brain et d'Ask Pulse</td>"),
     ("    <tr><td>Pulse Brain and Ask Pulse calculations</td>", "    <tr><td>What the assistant reads to answer you: calendar, reminders, unlocked notes, contacts, places and trips</td><td>Read on your device when you ask, and only what you leave on in \"What Pulse knows about you\". For a longer request, the relevant part goes through Apple's Private Cloud Compute, not stored. Never on our servers.</td></tr>\n"
      "    <tr><td>Your sleep and steps (Apple Health), if you allow it</td><td>Read on your iPhone. A summary is kept in your private iCloud so it can appear on your iPad and Mac. The assistant only uses it if you turn on Health, which is off to begin with. Never on our servers, never for advertising.</td></tr>\n"
      "    <tr><td>Your rules and what Pulse learns about your habits</td><td>On your device, and in your private iCloud if you turn on \"Back up to iCloud\". The button to forget everything erases them.</td></tr>\n"
      "    <tr><td>Your lists for two: places, hearts, first names and free moments</td><td>In iCloud, shared only with the person you invite. They never see what's in your calendar. Never on our servers.</td></tr>\n    <tr><td>Your voice, when you talk to Pulse</td><td>Transcribed by Apple's speech recognition, on your device when possible, otherwise by Apple's service. The audio is not recorded. Never on our servers.</td></tr>\n    <tr><td>Pulse Brain and Ask Pulse calculations</td>")):
        assert s.count(o) == 1, (p, o[:60], s.count(o)); s = s.replace(o, n)
    wr(p, s)

# ---- caches
for p in ("shared/i18n.js", "shared/i18n-boot.js"):
    s = rd(p); s, n = re.subn(r'(DICT_V = ")(\d+)', lambda m: m[1]+str(int(m[2])+1), s); assert n == 1; wr(p, s)
for f in R.rglob("*.html"):
    if ".git" in f.parts: continue
    s = f.read_text(encoding="utf-8"); t = re.sub(r'(i18n(?:-boot)?\.js\?v=(?:apple)?)(\d+)', lambda m: m[1]+str(int(m[2])+1), s)
    if t != s: f.write_text(t, encoding="utf-8")
subprocess.run([sys.executable, str(R/"tools/split_i18n.py")], check=True, stdout=subprocess.DEVNULL)
subprocess.run([sys.executable, str(R/"tools/build_changelog.py")], check=True)
