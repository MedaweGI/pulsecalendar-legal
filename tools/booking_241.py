#!/usr/bin/env python3
"""Pulse Booking sur le site : section de l'accueil, rubrique des Fonctions, Nouveautés, presse et llms.txt, en 34 langues.
Lancé par tools/sortie.sh après prochaine.py (les pages doivent déjà parler de la version).  python3 tools/booking_241.py 2.4.1
Écrans : node --experimental-websocket tools/booking/captures.mjs <dossier temporaire>"""
import json, re, html, subprocess, pathlib, sys, zipfile
VER = sys.argv[1]; R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R/"tools"))
from booking_phrases import FR, T
APP = pathlib.Path.home()/"Developer/PulseCalendar/PulseCalendar"; E = html.escape
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
assert 'id="booking"' not in rd("index.html"), "déjà fait : passer par tools/sortie.sh"
def une(s, a, b): assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
LANGS = [l for l in D if l != "en-US"]; assert set(LANGS) == set(T) and all(len(T[l]) == len(FR) for l in T)
S = {l: json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP/f"{l}.lproj/Localizable.strings")])) for l in LANGS+["fr"]}
def val(x, l="fr"): return (FR if l == "fr" else T[l])[x] if isinstance(x, int) else S[l][x].strip().replace("\u00a0", " ").replace("\u202f", " ") if l == "fr" else S[l][x].strip()   # la page compare sans espaces insécables

TITRE, SOUS, LIEN, VALIDE = "pulseBooking.home.empty.title", "pulseBooking.home.empty.body", "pulseBooking.intro.card1.body", "pulseBooking.intro.card2.body"
# (nom, phrase, Pro, sur l'accueil, nouveau)
I = [("booking.travel","booking.travel.hint",1,1,1), ("booking.sectors","booking.sectors.hint",1,1,1), ("booking.clients","booking.clients.subtitle",1,1,1), ("pulseBooking.intro.card5.title","pulseBooking.intro.card5.body",1,1,0),
     ("booking.page","booking.page.subtitle",0,1,1), ("booking.seats","booking.seats.hint",0,1,1), ("booking.waitlist","booking.waitlist.hint",0,1,1), ("booking.questions","booking.questions.hint",0,1,1),
     ("booking.again","booking.again.hint",1,0,1), ("booking.cards","booking.cards.hint",0,0,1), ("pulseBooking.intro.card2.title",VALIDE,1,0,0)]
cles = {0,1,2,3,4,5,6,TITRE,SOUS,LIEN,VALIDE} | {x for i in I for x in i[:2]}; new = 0
for l in LANGS:
    for k in cles:
        f, v = val(k), val(k, l); assert v and v != k, (l, k)
        if f in D[l]:
            if D[l][f] != v: print("déjà traduit, gardé :", l, "|", f[:40], "|", D[l][f][:40], "|", v[:40])
            continue
        D[l][f] = v; new += 1
print("Pulse Booking : phrases ajoutées", new)

tel = lambda n: ('<div class="iphone"><div class="iphone-buttons-left"></div><div class="iphone-volume2"></div><div class="iphone-buttons-right"></div><div class="iphone-screen"><div class="iphone-notch"></div>'
                 f'<img class="screen-photo" src="/assets/screens/{n}.jpg?v=1" alt="" loading="lazy" decoding="async"/></div></div>')
joli = lambda x: re.sub(r"(\d) h\b", "\\1\u00a0h", x)   # « 1 h » ne se coupe pas
t = lambda k: E(joli(val(k)), quote=False)
# ---- Accueil
pas = "\n".join(f'    <li class="reveal"><div class="bk-phone" aria-hidden="true">{tel(n)}</div><div class="bk-step"><h3>{t(h)}</h3><p>{t(p)}</p></div></li>' for n,h,p in (("bookingpage",0,LIEN),("bookingdone",1,2),("bookingnotif",3,VALIDE)))
MARQUE = ' <span class="bk-pro">Pro</span>'
lignes = "\n".join(f'        <li><h4><span>{t(n)}</span>{MARQUE if pro else ""}</h4><p>{t(p)}</p></li>' for n,p,pro,acc,_ in I if acc)
sec = f'''<!-- ===== PULSE BOOKING (tools/booking_241.py) ===== -->
<section class="block" id="booking">
  <div class="reveal">
    <span class="section-eyebrow">Pulse Booking</span>
    <h2 class="section-title">{t(TITRE)}</h2>
    <p class="section-sub">{t(SOUS)}</p>
  </div>
  <ol class="bk-steps">
{pas}
  </ol>
  <div class="bk-job reveal">
    <div class="bk-phone" aria-hidden="true">{tel("bookingtrip")}</div>
    <div>
      <h3>{t(4)}</h3>
      <ul class="bk-list">
{lignes}
      </ul>
      <p class="bk-note">{t(5)}</p>
    </div>
  </div>
</section>

'''
s = rd("index.html"); s = une(s, "<!-- ===== WIDGETS ===== -->", sec+"<!-- ===== WIDGETS ===== -->")
css = '''
  /* Pulse Booking (20/12/2026) : trois étapes, puis ce qui sert aux pros. Mêmes téléphones que la galerie, réduits à 70 %. */
  .bk-steps { list-style: none; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; max-width: 1080px; margin: 64px auto 0; }
  .bk-phone { width: 241px; height: 515px; direction: ltr; flex-shrink: 0; }
  .bk-phone > .iphone { transform: scale(0.7); transform-origin: top left; box-shadow: inset 0 0 0 .5px rgba(255,255,255,.45), inset 0 0 0 1px rgba(0,0,0,.35), 0 0 0 .5px rgba(99,99,102,.6), 0 30px 60px -24px rgba(0,0,0,.45); }
  .bk-phone .iphone-screen::after { box-shadow: inset 0 0 0 7px #0b0b0c; }
  .bk-steps .bk-phone { margin: 0 auto 32px; }
  .bk-step { max-width: 310px; margin: 0 auto; text-align: center; }
  .bk-step h3 { font-size: 21px; font-weight: 600; letter-spacing: -0.02em; line-height: 1.2; margin-bottom: 8px; text-wrap: balance; }
  .bk-step p { font-size: 15px; color: var(--text-2); line-height: 1.5; text-wrap: pretty; }
  .bk-job { display: grid; grid-template-columns: 241px minmax(0, 1fr); gap: 72px; align-items: center; max-width: 1080px; margin: 96px auto 0; }
  .bk-job h3 { font-size: clamp(26px, 3vw, 36px); font-weight: 700; letter-spacing: -0.025em; line-height: 1.12; text-wrap: balance; }
  .bk-list { list-style: none; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 40px; margin-top: 18px; }
  .bk-list li { padding: 15px 0; border-bottom: 1px solid var(--border); }
  .bk-list h4 { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 8px; font-size: 16px; font-weight: 600; letter-spacing: -0.01em; margin-bottom: 4px; }
  .bk-list p { font-size: 14.5px; color: var(--text-2); line-height: 1.5; text-wrap: pretty; }
  .bk-pro { font-size: 11px; font-weight: 600; padding: 2px 7px; border-radius: 6px; color: #f0c060; background: rgba(240,192,96,.14); }
  html[data-theme="light"] .bk-pro { color: #8a5a00; background: rgba(214,150,30,.15); }
  .bk-note { font-size: 14.5px; color: var(--text-2); margin-top: 20px; }
  @media (max-width: 900px) {
    .bk-steps { grid-template-columns: minmax(0, 1fr); gap: 56px; }
    .bk-steps .bk-phone { margin-bottom: 24px; }
    .bk-job { grid-template-columns: minmax(0, 1fr); gap: 40px; margin-top: 72px; }
    .bk-job > .bk-phone { margin: 0 auto; }
  }
  @media (max-width: 620px) { .bk-list { grid-template-columns: minmax(0, 1fr); } }
'''
h = rd("shared/home.css"); anc = "\n  /* ==========================================================================\n     MODULES COMPLÉMENTAIRES"; wr("shared/home.css", une(h, anc, css+anc))

# ---- Fonctions : une rubrique à elle, l'ancienne « Page de réservation » y déménage
f = rd("features/index.html")
m = re.search(r'<article class="af-item"[^>]*><h3><span class="af-name">Page de réservation</span>.*?</article>', f, re.S); f = f.replace(m[0], "", 1)
arts = "".join(f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="{"1" if n else ""}" data-dev=""><h3><span class="af-name">{E(val(x))}</span>'+('<span class="af-tag af-pro">Pro</span>' if pro else "")+('<span class="af-tag af-new">Nouveau</span>' if n else "")+f'</h3><p>{E(joli(val(p)))}</p></article>' for x,p,pro,_,n in I)
cat = (f'<section class="af-cat" id="booking" aria-labelledby="h-booking"><div class="af-grid"><div><h2 id="h-booking">Pulse Booking</h2><p class="af-intro">{E(val(SOUS))}</p><div class="af-list">{m[0]}{arts}</div></div>'
       f'<div class="af-art"><div class="af-phone" aria-hidden="true">{tel("bookingpage")}</div></div></div></section>')
f = une(f, '<section class="af-cat" id="agenda"', cat+'\n\n<section class="af-cat" id="agenda"')
f = une(f, '<li><a href="#agenda" data-id="agenda">', '<li><a href="#booking" data-id="booking"><span>Pulse Booking</span><span class="af-n">0</span></a></li><li><a href="#agenda" data-id="agenda">')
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
    if k0 in D[l]: D[l][f"Voir les {tot} fonctions"] = re.sub(r"\d{3}", str(tot), D[l].pop(k0))
wr("index.html", une(s, f"Voir les {old} fonctions", f"Voir les {tot} fonctions")); wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])

# ---- Nouveautés : juste après l'assistant
c = rd("tools/build_changelog.py"); q = lambda x: json.dumps(x, ensure_ascii=False); i = c.index(f'v="{VER}"'); j = c.index("Ta semaine qui arrive", i); j = c.rindex("\n", 0, j)+1
li = f'  ("Pulse Booking", "", {q(FR[6])}),\n'+"".join(f'  ({q(val(x))}, PRO, {q(val(p))}),\n' for x,p in (("booking.travel","booking.travel.hint"),("booking.sectors","booking.sectors.hint")))
wr("tools/build_changelog.py", c[:j]+li+c[j:])

# ---- Presse et llms.txt
PE = "Pulse Booking grows up for people who take appointments for a living. Clients pick a time on a page with your photo, services and prices, with no account and no app, and a notification tells you who booked and when. Group sessions, a waiting list and up to ten questions are free. Pulse Pro adds automatic confirmation, travel time between clients, days grouped by area, client records and packages."
PF = "Pulse Booking s'ouvre à ceux qui prennent des rendez-vous pour vivre. Le client choisit son heure sur une page avec ta photo, tes prestations et tes prix, sans compte ni application, et une notification te dit qui a réservé et quand. Séances en groupe, liste d'attente et jusqu'à dix questions sont gratuites. Pulse Pro ajoute la confirmation automatique, le temps de trajet entre deux clients, les journées regroupées par secteur, les fiches clients et les forfaits."
P = R/"press/assets"; p = rd("press/index.html")
for X, ancre, r, fiche, titre in ((PE, "It builds on 2.4.0", "press-release-en.md", "fact-sheet-en.md", "Pulse Booking:"), (PF, "Elle s'ajoute à la 2.4.0", "press-release-fr.md", "fact-sheet-fr.md", "Pulse Booking :")):
    x = (P/r).read_text(encoding="utf-8"); (P/r).write_text(une(x, ancre, X+"\n\n"+ancre), encoding="utf-8")
    p = une(p, E(ancre, quote=False), E(X, quote=False)+" "+E(ancre, quote=False))
    x = (P/fiche).read_text(encoding="utf-8"); m = re.search(r"^- \*\*Ask Pulse", x, re.M); (P/fiche).write_text(x[:m.start()]+f"- **{titre}** {X.split('. ',1)[1]}\n"+x[m.start():], encoding="utf-8")
wr("press/index.html", p); z = R/"press/pulsecalendar-press-kit.zip"; nz = z.with_suffix(".new")
with zipfile.ZipFile(z) as x, zipfile.ZipFile(nz, "w", zipfile.ZIP_DEFLATED) as y:
    for n in x.namelist(): y.writestr(n, (P/n).read_bytes() if n.endswith(".md") else x.read(n))
nz.replace(z)
t_ = rd("llms.txt"); t_ = une(t_, "Pulse Booking for sharing availabilities.", "Pulse Booking for taking appointments online: a public page with photo, services and prices, group sessions, a waiting list and up to ten questions for free; automatic confirmation, reminders, travel time, days grouped by area, client records and packages with Pulse Pro. Pulse doesn't collect payments.")
wr("llms.txt", re.sub(rf"\b{old}( features)", rf"{tot}\1", t_.replace(f"({old})", f"({tot})")))
subprocess.run([sys.executable, str(R/"tools/split_i18n.py")], check=True, stdout=subprocess.DEVNULL)
subprocess.run([sys.executable, str(R/"tools/build_changelog.py")], check=True)
