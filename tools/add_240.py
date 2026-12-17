#!/usr/bin/env python3
"""2.4.0 : reprend dans i18n-data.js les phrases de « Quoi de neuf » de l'app, déjà traduites en 34 langues,
et écrit la version en tête de build_changelog.py ainsi que les fonctions dans features/index.html. Se relance sans doublon."""
import json, re, html, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
APP = pathlib.Path.home()/"Developer/PulseCalendar/PulseCalendar"
X = {}; exec((pathlib.Path.home()/".pulse-signing/tr_240/phrases.py").read_text(encoding="utf-8"), X)   # phrases des notes App Store
def strings(l):
    S = raw(l); _, S["news.x.word"], S["news.x.ics"], S["news.x.tv"], S["news.x.logo"], _ = X["P"][l]
    S["news.x.logo"] = re.sub(r"^[^:：]*[:：]\s*", "", S["news.x.logo"]); S["news.x.logo"] = S["news.x.logo"][0].upper()+S["news.x.logo"][1:]
    S["export.import"] = re.sub(r"\s*[(（].*?[)）]", "", S["export.import"]).strip()
    return S
def raw(l):
    return json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP/f"{l}.lproj/Localizable.strings")]))
clean = lambda s: s.replace("**","").strip()
def txt(S, keys, l):
    return ("" if l in ("ja","zh-Hans","zh-Hant") else " ").join(clean(S["news."+k]) for k in keys)
def dot(s, l):
    return s if s[-1] in ".。।!?" or l=="th" else s+{"ja":"。","zh-Hans":"。","zh-Hant":"。","hi":"।"}.get(l,".")
TITLE = ["places.t"]
# (nom, réservé/appareil, phrases, rubrique de la page Fonctions ou None)
I = [("places.title","pro",["places.d","places.how","places.stats","places.same","x.tv"],"suivis"),
     ("news.who.t","",["who.d","who.how"],"suivis"),
     ("news.free.t","",["free.d"],None),
     ("news.more.flight.t","",["more.flight.s"],"rendez-vous"),
     ("news.year.t","",["year.d","year.hol"],None),
     ("news.title.t","iPhone",["title.d","title.tap","title.hold"],None),
     ("news.plus.t","iPhone",["plus.d","plus.hold","swapped"],None),
     ("news.hover.t","iPad · Mac",["hover.how"],"appareils"),
     ("news.ideas.t","",["ideas.d"],"suivis"),
     ("news.more.search.t","",["more.search.s"],"ia"),
     ("bulk.edit.title","",["more.bulk.s","x.word"],"rendez-vous"),
     ("export.import","",["x.ics"],None),
     ("collections.title","",["x.logo"],None)]
FR = strings("fr")
src = (R/"shared/i18n-data.js").read_text(encoding="utf-8"); a, b = src.index("{"), src.rindex("}")+1
D = json.loads(src[a:b]); new = 0
for l in D:
    if l == "en-US": continue
    S = strings(l)
    P = {dot(txt(FR,TITLE,"fr"),"fr"): dot(txt(S,TITLE,l),l)}
    for n,_,k,_c in I:
        P[clean(FR[n])] = clean(S[n]); P[txt(FR,k,"fr")] = txt(S,k,l)
    P["16 décembre 2026"] = D[l]["14 décembre 2026"].replace("14","16")
    for k,v in P.items():
        if k in D[l] and D[l][k] != v: print("déjà traduit autrement, gardé :", l, k[:40], "|", D[l][k][:40], "|", v[:40]); continue
        new += k not in D[l]; D[l][k] = v
# ---- Rubrique Widgets : noms et phrases de la galerie de widgets de l'app (sans « Prochaine prière »)
import sys; sys.path.insert(0,str(R/"tools")); from widgets_names import P as LIEU, PT
def wl10n(p):
    out={}; l=None
    for line in open(p,encoding="utf-8"):
        m=re.match(r'\s*private static let (\w+): \[String: String\] = \[',line)
        if m: l={"zhHant":"zh-Hant","zh":"zh-Hans"}.get(m[1],m[1]); out[l]={}
        if l:
            for k,v in re.findall(r'"widget\.([a-zA-Z0-9_.]+)"\s*:\s*"((?:[^"\\]|\\.)*)"',line): out[l][k]=v.replace('\\"','"')
    return out
WL = wl10n(APP.parent/"PulseWidget/WidgetL10n.swift")
WL["pt-BR"]=WL.pop("pt"); WL["pt-PT"]={**WL["pt-BR"],**PT}
def cpl(l): return json.loads(subprocess.check_output(["plutil","-convert","json","-o","-",str(APP.parent/f"PulseWatchComplications/{l}.lproj/Localizable.strings")]))
H,L,C,A = "Écran d'accueil","Écran verrouillé","Centre de contrôle","Apple Watch"
# (nom fr, clé du nom, phrase fr, clé de la phrase, emplacement, pro, nouveau)
WID = [
 ("Mes disponibilités","avail.name","Tes créneaux libres des sept prochains jours, heure par heure.","avail.desc",H,"",1),
 ("Densité de disponibilité","density.name","Cinq semaines d'un coup d'œil : plus la case est verte, plus la journée est libre.","density.desc",H,"",1),
 ("Agenda du jour","agenda.name","La liste des rendez-vous du jour, avec des flèches pour changer de jour.","agenda.desc",H,"",0),
 ("Agenda","agenda.medium.name","La date et l'agenda du jour, avec un mini-mois. Plusieurs couleurs disponibles.","agenda.medium.desc",H,"",0),
 ("À venir","config.upcomingSmall.name","Tes 3 prochains rendez-vous, aussi dans CarPlay.","config.upcomingSmall.desc",H,"",0),
 ("Aujourd'hui","calendar.today","La date du jour et le nombre de rendez-vous. Plusieurs couleurs disponibles.","agenda.small.desc",H,"",0),
 ("Mois","config.month.name","Le mois en un coup d'œil. Ajoute-le plusieurs fois avec différentes couleurs.","config.month.desc",H,"",0),
 ("Icône","icon.name","La date du jour avec un bandeau coloré, comme une icône de calendrier.","icon.desc",H,"",0),
 ("Anniversaires","birthdays.name","Les prochains anniversaires avec compte à rebours.","birthdays.desc",H,"",0),
 ("De saison","seasons.title","Fruits, légumes et fleurs de saison, et la lune du jour.","seasons.desc",H,"Module Saisons",0),
 ("Prochain rendez-vous","cpl.next.title","La date du jour et ton prochain rendez-vous sur l'écran verrouillé.","config.lock.desc",L,"",0),
 ("Prochains rendez-vous","config.upcoming.name","Tes 3 prochains rendez-vous sur ton écran verrouillé.","config.upcoming.desc",L,"",0),
 ("3 semaines","config.threeWeeks.name","Cette semaine et les deux suivantes sur ton écran verrouillé, avec un trait qui montre les journées chargées.","config.threeWeeks.desc",L,"",0),
 ("Day Battery","battery.name","La batterie de ta journée : ton Pulse Score en temps réel sur ton écran verrouillé.","battery.desc",L,"pro",0),
 ("Dictée vocale","voice.title","Touche pour dicter un événement à la voix.","voice.description",L,"",0),
 ("Dicter","voice.controlDisplayName","Dicte un événement à la voix dans Pulse.","voice.controlDescription",C,"",0),
 ("Nouvel événement","quickAdd.controlDisplayName","Ajoute un événement dans Pulse en un geste.","quickAdd.controlDescription",C,"",0),
 ("Pulse Score",None,"Ton score Pulse du jour, en un coup d'œil.","cpl.score.desc",A,"",0),
 ("Ton prochain rendez-vous","cpl.next.title","Le prochain événement de ton agenda.","cpl.next.desc",A,"",0),
 ("Batterie du jour","cpl.day.title","Le pourcentage de la journée écoulée.","cpl.day.desc",A,"",0),
 ("Série","cpl.streak.title","Ta meilleure série en cours.","cpl.streak.desc",A,"",0),
 ("Tes suivis","cpl.suivi.titleShort","Touche pour ouvrir tes suivis. Les habitudes en retard s'affichent.","cpl.suivi.desc",A,"",0),
 ("Saisie rapide","cpl.mic.title","Touche pour dicter un événement à planifier.","cpl.mic.desc",A,"",0),
]
ESS = "L'essentiel sans ouvrir l'app."
REM = "Tes rappels s'affichent dans tes widgets avec tes rendez-vous : touche le rond pour en cocher un sans ouvrir Pulse (iOS 17 ou macOS 14 minimum)."
nu = lambda v: re.sub(r"^Pulse\s*[·•:]\s*","",v).strip()
for l in D:
    if l == "en-US": continue
    cw = cpl(l); g = lambda k: cw[k] if k.startswith("cpl.") else WL[l][k]
    Q = {"Notifications": strings(l)[next(k for k,v in FR.items() if v=="Notifications")], "Module Saisons": WL[l]["seasons.locked"]}
    for n in LIEU: Q[n] = LIEU[n][l]
    for n,kn,t,kt,*_ in WID:
        if kn: Q.setdefault(n, re.sub(r"\s*[(（].*?[)）]","",nu(g(kn))))
        Q[t] = g(kt)
    for k,v in Q.items():
        if k not in D[l]: D[l][k]=v; new+=1
        elif D[l][k]!=v and l in ("en","de"): print("gardé :",l,k,"|",D[l][k],"|",v)
    assert REM in D[l]
(R/"shared/i18n-data.js").write_text(src[:a]+json.dumps(D,ensure_ascii=False,indent=1)+src[b:],encoding="utf-8")
print("phrases ajoutées", new)
p = R/"tools/build_changelog.py"; s = p.read_text(encoding="utf-8")
s = s.replace('dict(v="2.3.18", iso="2026-12", date="Décembre 2026"','dict(v="2.3.18", iso="2026-12-16", date="16 décembre 2026"')
if 'v="2.4.0"' not in s:
    it = "\n".join(f'  ({json.dumps(clean(FR[n]),ensure_ascii=False)}, {"PRO" if t=="pro" else json.dumps(t,ensure_ascii=False)}, {json.dumps(txt(FR,k,"fr"),ensure_ascii=False)}),' for n,t,k,_ in I)
    s = s.replace("V = [\n", f'V = [\n dict(v="2.4.0", iso="2026-12", date="Décembre 2026", dev="iPhone · iPad · Mac",\n  t={json.dumps(dot(txt(FR,TITLE,"fr"),"fr"),ensure_ascii=False)}, items=[\n{it}\n ]),\n',1)
p.write_text(s,encoding="utf-8")
p = R/"features/index.html"; s = p.read_text(encoding="utf-8"); E = lambda x: html.escape(x)
add = 0
for n,t,k,c in I:
    nom = clean(FR[n])
    if not c or f'<span class="af-name">{E(nom)}</span>' in s: continue
    pro = t=="pro"; dev = "desk" if "Mac" in t else ""
    art = (f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="1" data-dev="{dev}"><h3><span class="af-name">{E(nom)}</span>'
           + ('<span class="af-tag af-pro">Pro</span>' if pro else '') + (f'<span class="af-dev">{t}</span>' if dev else '')
           + f'<span class="af-tag af-new">Nouveau</span></h3><p>{E(txt(FR,k,"fr"))}</p></article>')
    i = s.index(f'<section class="af-cat" id="{c}"'); j = s.index('<div class="af-list">', i)+len('<div class="af-list">')
    s = s[:j]+art+s[j:]; add += 1
if 'id="notifications"' not in s:
    i = s.index('<section class="af-cat" id="widgets"'); j = s.index("</section>", i)+10; old = s[i:j]
    arts = {html.unescape(re.search(r'af-name">(.*?)<',x)[1]): x for x in re.findall(r'<article.*?</article>', old)}
    notif = "".join(arts[x] for x in ("Demain, chaque soir","Rappeler dans 10 minutes","Alertes du Calendrier"))
    def art(n,t,ou,pro,neuf):
        return (f'<article class="af-item" data-pro="{"1" if pro else ""}" data-new="{"1" if neuf else ""}" data-dev="{"watch" if ou==A else ""}"><h3><span class="af-name">{E(n)}</span>'
          + (f'<span class="af-dev">{E(ou)}</span>' if ou else "") + ('<span class="af-tag af-pro">Pro</span>' if pro=="pro" else f'<span class="af-tag af-pro">{E(pro)}</span>' if pro else "")
          + ('<span class="af-tag af-new">Nouveau</span>' if neuf else "") + f'</h3><p>{E(t)}</p></article>')
    sec = lambda c,h,p,x: f'<section class="af-cat" id="{c}" aria-labelledby="h-{c}"><div class="af-grid af-noart"><div><h2 id="h-{c}">{h}</h2>{p}<div class="af-list">{x}</div></div></div></section>'
    s = s[:i]+sec("widgets","Widgets",f'<p class="af-intro">{E(ESS)}</p>', "".join(art(n,t,ou,pro,neuf) for n,_,t,_k,ou,pro,neuf in WID)+art("Rappels",REM,"","",0))+"\n"+sec("notifications","Notifications","",notif)+s[j:]
    s = re.sub(r'<li><a href="#widgets" data-id="widgets"><span>[^<]*</span>(<span class="af-n">\d+</span></a></li>)', r'<li><a href="#widgets" data-id="widgets"><span>Widgets</span>\1<li><a href="#notifications" data-id="notifications"><span>Notifications</span>\1', s)
for c in set(re.findall(r'<section class="af-cat" id="([^"]+)"', s)):
    i = s.index(f'<section class="af-cat" id="{c}"'); m = s[i:s.index("</section>", i)].count('<article class="af-item"')
    s = re.sub(rf'(data-id="{c}"><span>[^<]*</span><span class="af-n">)\d+', rf'\g<1>{m}', s)
tot = s.count('<article class="af-item"'); s = re.sub(r'(af-tally"><strong>)\d+', rf'\g<1>{tot}', s)
names = [html.unescape(x) for x in re.findall(r'<span class="af-name">(.*?)</span>', s)]
k = s.index('"itemListElement": [', s.index('"numberOfItems"')); z = s.index("\n  ]", k)+4
s = s[:k]+'"itemListElement": '+json.dumps([{"@type":"ListItem","position":q,"name":x} for q,x in enumerate(names,1)],ensure_ascii=False,indent=1).replace("\n","\n  ")+s[z:]
s = re.sub(r'("numberOfItems": )\d+', rf'\g<1>{tot}', s)
p.write_text(s,encoding="utf-8"); print("fonctions", tot, "ajoutées", add)

for f in ("index.html","llms.txt"):
    p = R/f; x = p.read_text(encoding="utf-8"); p.write_text(re.sub(r"\b(?:154|161)\b( fonctions| features)", rf"{tot}\1", x), encoding="utf-8")
x = (R/"shared/i18n-data.js").read_text(encoding="utf-8")
x = re.sub(r'"Voir les 154 fonctions": "[^"]*"', lambda m: re.sub(r"154|161",str(tot),m[0]), x); (R/"shared/i18n-data.js").write_text(x, encoding="utf-8")
