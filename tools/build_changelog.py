#!/usr/bin/env python3
"""Page « Nouveautés » (/changelog/). Ajouter une version EN TÊTE de V, puis relancer.
Reprend l'en-tête, le menu et le pied de page de features/index.html.
Règle : seulement ce qui change la vie des gens, jamais la liste des petits correctifs."""
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
PRO = "pro"
V = [
 dict(v="2.3.18", iso="2026-12", date="Décembre 2026", dev="iPhone, iPad, Mac et Apple Watch",
  t="Le sport entre dans ton agenda, et le Mois change de visage.", img="month", items=[
  ("Sport, nouveau module", PRO, "Choisis tes sports parmi 39 et planifie ta semaine : tes séances se placent dans ton agenda, et chacune est guidée. Aussi en achat unique."),
  ("Une page de calendrier", "", "En vue Mois, le jour choisi s'affiche comme une page de calendrier. Sur iPhone, un appui long sur une date montre toute la journée en grand."),
  ("L'essentiel sous chaque rendez-vous", "", "L'heure de départ, les personnes, la visio à rejoindre et les choses à apporter."),
  ("Alertes longtemps à l'avance", "", "Jusqu'à 30 jours avant, ou au délai de ton choix."),
  ("Aujourd'hui, en plus grand", "", "Sur iPad et Mac, ton prochain rendez-vous passe en tête, et demain s'affiche en aperçu."),
 ]),
 dict(v="2.3.17", iso="2026-12-14", date="14 décembre 2026", dev="iPhone, iPad et Mac",
  t="Tes rappels rejoignent tes widgets.", items=[
  ("Rappels dans les widgets", "", "Ils s'affichent avec tes rendez-vous. Touche le rond pour en cocher un sans ouvrir Pulse."),
  ("Le trajet en direct, redessiné", PRO, "L'heure d'arrivée, ton avance ou ton retard, et le chemin jusqu'au drapeau d'arrivée."),
  ("Prévisions sur 10 jours", PRO, "La météo des dix prochains jours, avec la courbe de chaque journée."),
  ("Des icônes claires et sombres", PRO, "Chaque icône a ses deux versions, et 26 nouvelles portent les couleurs d'un pays."),
  ("Pourquoi ton score bouge", "", "Évolution Pulse explique ce qui fait monter ou baisser ta journée."),
 ]),
 dict(v="2.3.15", iso="2026-12-09", date="9 décembre 2026", dev="iPhone et iPad, puis Mac avec la 2.3.16",
  t="Cinq modules pour les papiers, les voyages et la santé.", items=[
  ("Voyages, Rendez-vous santé, Entretien et Classe", PRO, "Photographie un billet, retrouve les contrôles à reprendre, suis la voiture et la maison, ou range tes cours en semaines A et B."),
  ("Papiers", "", "Gratuit : tes pièces d'identité et leurs dates de validité, avec un rappel avant l'échéance."),
  ("Rendez-vous privé", "", "Son titre et son lieu sont masqués dans les widgets, les notifications et sur la montre."),
  ("Annuler sans supprimer", "", "Le rendez-vous reste dans l'agenda, barré, et tu peux le rétablir."),
  ("Bloquer mes créneaux", "", "Tes rendez-vous pro apparaissent en « Occupé » dans un calendrier partagé, sans titre ni lieu."),
 ]),
 dict(v="2.3.14", iso="2026-12-06", date="6 décembre 2026", dev="iPhone, iPad et Mac",
  t="Des rappels faits pour être vraiment terminés.", items=[
  ("Sous-tâches et Ma journée", "", "Découpe un rappel en étapes, et réunis ceux que tu veux faire aujourd'hui."),
  ("Répéter après l'avoir fait", "", "Avec « 3 mois après l'avoir fait », le suivant part du jour où tu coches."),
  ("Écris « rappelle-moi »", "", "« Rappelle-moi d'appeler le garage demain 10h » crée un rappel, pas un rendez-vous."),
  ("Essaie un thème sur ton agenda", "", "Il s'applique en direct, puis tu gardes ou tu annules. Les thèmes Pro s'essaient aussi."),
  ("Historique d'un suivi", PRO, "Deux mois en calendrier, ta meilleure série et le jour le plus fragile."),
 ]),
]
e = lambda s: html.escape(s, quote=False)
def phone(n):
    return ('<div class="af-art cl-art"><div class="af-phone" aria-hidden="true"><div class="iphone"><div class="iphone-buttons-left"></div><div class="iphone-volume2"></div><div class="iphone-buttons-right"></div><div class="iphone-screen"><div class="iphone-notch"></div>'
            f'<img class="screen-photo" src="/assets/screens/{n}.jpg?v=16" alt="" decoding="async"/></div></div></div></div>')
def ver(x):
    it = "".join(f'<li><h3><span>{e(a)}</span>{"<span class=%saf-tag af-pro%s>Pro</span>" % (chr(34),chr(34)) if p else ""}</h3><p>{e(d)}</p></li>' for a,p,d in x["items"])
    i = x["v"].replace(".","-")
    return (f'<article class="cl-ver{" cl-hasart" if x.get("img") else ""}" id="v{i}" aria-labelledby="t{i}">'
            f'<div class="cl-side"><p class="cl-num">{x["v"]}</p><p class="cl-date"><time datetime="{x["iso"]}">{e(x["date"])}</time></p><p class="cl-dev">{e(x["dev"])}</p></div>'
            f'<div class="cl-main"><h2 id="t{i}">{e(x["t"])}</h2><ul class="cl-list">{it}</ul></div>{phone(x["img"]) if x.get("img") else ""}</article>')
s = (R/"features/index.html").read_text(encoding="utf-8")
T = "Nouveautés de Pulse Calendar · versions iPhone, iPad et Mac"
D = "Ce qui a changé dans Pulse Calendar, version après version : nouveaux modules, rappels, widgets, météo et agenda."
head = s[:s.index('<script type="application/ld+json">')]
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head)
head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m[1]+D, head)
head = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m[1]+"Quoi de neuf dans Pulse", head)
head = head.replace("https://pulsecalendar.app/features/", "https://pulsecalendar.app/changelog/")
head = re.sub(r"<!-- Page « Toutes les fonctions ».*?-->", "<!-- Page « Nouveautés », générée par tools/build_changelog.py -->", head, flags=re.S)
head = head.replace('<link rel="stylesheet" href="/shared/all-features.css?v=2"/>', '<link rel="stylesheet" href="/shared/all-features.css?v=2"/>\n<link rel="stylesheet" href="/shared/changelog.css?v=1"/>')
nav = s[s.index('<nav class="nav">'):s.index('</nav>', s.index('<nav class="nav">'))+6]
end = s[s.index('<div class="af-wrap af-end">'):].replace('<script defer src="/shared/all-features.js?v=1"></script>\n', "")
body = f'''<header class="af-wrap af-head cl-head">
  <div>
    <p class="af-eyebrow">Nouveautés</p>
    <h1>Quoi de neuf dans Pulse.</h1>
    <p class="af-lead">Pulse s'améliore presque chaque semaine. Voici ce qui a vraiment changé, version après version.</p>
  </div>
</header>
<main class="af-wrap cl-body">
{chr(10).join(ver(x) for x in V)}
<p class="cl-more">Tout ce que Pulse sait faire aujourd'hui est sur la page <a href="/features/">Toutes les fonctions</a>. Une idée, un souci ? Écris-nous à <a href="mailto:contact@pulsecalendar.app">contact@pulsecalendar.app</a>.</p>
</main>

'''
(R/"changelog/index.html").write_text(head+"</head>\n<body class=\"af-page cl-page\">\n"+nav+"\n\n"+body+end, encoding="utf-8")
print("ok", len(V), "versions")
