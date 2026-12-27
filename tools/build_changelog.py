#!/usr/bin/env python3
"""Page « Nouveautés » (/changelog/). Ajouter une version EN TÊTE de V, puis relancer.
Reprend l'en-tête, le menu et le pied de page de features/index.html.
Les phrases reprennent celles de features/index.html, déjà traduites ; tout texte nouveau va dans
shared/i18n-data.js (33 langues) puis tools/split_i18n.py et DICT_V.
Règle : seulement ce qui change la vie des gens, jamais la liste des petits correctifs."""
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
PRO = "pro"
V = [
 dict(v="2.5.0", iso="2026-12", date="Décembre 2026", dev="iPhone · iPad · Mac",
  t="Ta journée se range devant toi.", img="brain", items=[
  ("Demande à Pulse", "", "Écris ou parle : tes messages d'un côté, ses réponses de l'autre. La mascotte t'écoute, réfléchit et te répond."),
  ("Pulse Autopilot", PRO, "Tu choisis jusqu'où il va. Quand une réunion déborde, il te demande si c'est fini et refait la suite de ta journée. Tu écris tes règles avec tes mots."),
  ("Pulse Brain", "", "Il te montre ce qui coince et une place pour chaque chose. Dis-lui comment tu vas, et il refait ta journée."),
  ("Trajet", "", "Touche un lieu : la carte, chaque moyen d'y aller, sa durée et l'heure de départ. Choisis « Chez moi » et aucun trajet n'est compté."),
  ("Flux", "iPhone", "Ta journée sur un fil : tes rendez-vous, ton temps libre et les tâches qui y tiennent. Touche une tâche pour la placer."),
  ("iPhone Duo", "", "Déplie-le et ta semaine s'ouvre avec lui, comme un accordéon. Touche un événement : ta journée reste d'un côté, sa fiche s'ouvre de l'autre."),
  ("Icône des calendriers", "", "Pro, perso… Elle s'affiche devant l'heure et le lieu de ses événements."),
  ("Congés à poser", "", "Un jour à poser avant un pont ? Pulse te le rappelle sous la date et le pose d'une touche."),
  ("Jours fériés", "", "Les jours fériés de ta région en Allemagne, en Suisse, au Canada, en Australie et au Royaume-Uni. Aux États-Unis, des dates de vacances scolaires pour chaque État."),
  ("Sports", "", "Le podium d'une course de F1 et le score d'un match terminé s'affichent dans ton agenda."),
  ("Alerte météo", "", "Une ligne sous la date quand une alerte est en cours, là où Apple la propose."),
  ("Zoom des heures", "iPhone · iPad", "Écarte deux doigts : l'heure que tu regardes reste sous tes doigts."),
  ("Modifier en masse", "", "Coche plusieurs événements, puis marque-les comme faits ou change leur icône."),
  ("Couleur des rappels", "", "Une seule couleur pour tous tes rappels, si tu préfères."),
  ("Voyages", PRO, "Le jour de ton arrivée dans un pays : l'heure sur place, les urgences et les jours fériés."),
  ("Anniversaires", "", "Un gâteau avec l'âge en bougies, la liste mois par mois et le signe de chacun. Envoie ta liste à un proche qui a Pulse."),
  ("Thèmes", "", "Rangés par familles. Essaie chacun en direct avant de choisir."),
  ("Blanc et Encre", PRO, "Un nouveau thème clair."),
  ("Lieux", PRO, "Tes vols aller et retour sur la carte, les endroits que tu as visités dans chaque pays et tes voyages année par année. Complète d'un coup les adresses qui manquent. Masque un événement que tu ne veux pas voir sur la carte. Il reste dans ton agenda."),
  ("Fêtes religieuses", "", "Catholiques, protestantes, orthodoxes, musulmanes, juives, hindoues ou bouddhistes : choisis celles à voir sous la date et touche une fête pour ses prochaines dates. Une courte explication dit ce que chacune célèbre."),
  ("Neuf pays de plus", "", "Leurs jours fériés dans ton agenda : Maroc, Algérie, Tunisie, Égypte, Inde, Mexique, Thaïlande, Indonésie et Malaisie. Et les fêtes traditionnelles chinoises."),
  ("Dates lunaire et hégirienne", "", "Une deuxième date sous chaque jour, dans la vue Mois et dans le widget Mois."),
 ]),
 dict(v="2.4.1", iso="2026-12-22", date="22 décembre 2026", dev="iPhone · iPad · Mac · Apple Watch",
  t="Un assistant qui connaît ton agenda.", img="assistant", items=[
  ("Conseil du jour", "", "Pas le temps de faire le trajet, deux rendez-vous à la même heure : Pulse te prévient dans ton agenda et propose une solution. Un seul conseil par jour."),
  ("Un plan à valider", "", "Demande-lui d'organiser ou de décaler. Il regarde aussi tes rappels, tes notes et tes contacts, puis te montre son plan. Rien ne change avant ton accord."),
  ("Parler à Pulse", "", "Touche le micro et parle : Pulse te répond à voix haute et te lit ta journée. Un widget pour l'écran d'accueil et l'écran verrouillé : un geste, et Pulse t'écoute."),
  ("Ce que Pulse sait de toi", "", "Tes règles, comme « pas de rendez-vous avant 10 h ». Tu choisis ce que Pulse peut lire, et tu peux tout effacer. Santé est désactivé au départ."),
  ("À côté de ton agenda", "iPad · Mac", "Sur grand écran, l'assistant s'ouvre dans une colonne à droite."),
  ("Pulse Booking", "", "Ta page avec photo, prestations et prix, des séances en groupe, une liste d'attente et tes propres questions."),
  ("Je me déplace", PRO, "Ton client donne son adresse et ne voit que les créneaux où tu as le temps d'arriver."),
  ("Regrouper par secteur", PRO, "Met en avant les jours où tu es déjà près de ton client."),
  ("Horaires décalés", PRO, "Hôpital, pompiers, usine, restaurant... Pulse prépare tes rythmes, ou tu colories tes jours toi-même. Vois qui travaille et qui est en repos, et échange un jour en deux touches. Gratuit pour tes invités."),
  ("Annuler", "", "Un événement supprimé par erreur revient d'une touche, sauf s'il a des invités. Tu règles le délai, de 5 secondes à 1 minute."),
  ("Mois", "iPhone", "Tire la barre pour réduire le mois semaine par semaine et laisser plus de place à ta liste."),
  ("Suivi", "", "Tes catégories comptent toutes tes années, avec un filtre par période."),
  ("Ta semaine qui arrive", PRO, "Ta plus grosse journée à venir, et ce que tu peux déplacer pour l'alléger. Seulement ce qui ne dépend que de toi."),
  ("Il y a un an, à cette période", "", "Ce que tu fais chaque année et qui n'est pas encore prévu, avec une date où tu es libre."),
  ("À voir", PRO, "Note les endroits où tu veux aller. Pulse te propose d'y passer quand tu es libre et tout près."),
  ("Ma journée sur place", PRO, "Pulse répartit tes lieux à voir par jour et par quartier, puis les ajoute à ton agenda."),
  ("Listes à deux", PRO, "Une liste de lieux à voir avec quelqu’un. Chacun ajoute et met un cœur, Pulse trouve quand vous êtes libres."),
  ("Mon globe", PRO, "Les pays de tes rendez-vous se colorent, et tes vols se dessinent en pointillé."),
  ("Voyages", PRO, "Tes séjours se regroupent par destination, et le trajet de tes vols apparaît sur la carte. Choisis une année pour ne voir qu'elle."),
  ("Ma carte", PRO, "Les lieux où tu vas, sur une vraie carte. Tu choisis la période et la catégorie."),
  ("Prochain voyage", PRO, "Dans combien de jours tu pars, tes dates et le décalage horaire."),
  ("Vue de la rue", "", "Regarde la rue d'un lieu avant d'y aller, dans la fiche du rendez-vous, là où Plans la propose."),
  ("Infos du lieu", "", "Le téléphone et le site d'un restaurant ou d'un musée, dans la fiche du rendez-vous. À partir d'iOS 18, la fiche de Plans montre aussi les horaires."),
  ("Chaîne", "", "Choisis la chaîne d'un match ou d'une course que tu regardes, même dans un autre pays. Son logo s'affiche dans ton agenda."),
  ("Itinéraire du vol", "", "Choisis tes aéroports, ou prends ton billet en photo : il est lu sur ton appareil et Pulse ne garde que les deux aéroports."),
  ("Semaine", "Apple Watch", "La semaine en haut, les rendez-vous du jour choisi en dessous."),
 ]),
 dict(v="2.4.0", iso="2026-12-17", date="17 décembre 2026", dev="iPhone · iPad · Mac",
  t="Tes lieux sur une carte.", img="places", items=[
  ("Lieux", PRO, "Les adresses de tes rendez-vous passés se posent sur une carte, avec leur nom. Les catégories s'ouvrent sur le côté : touches-en une ou plusieurs, la carte suit. Analyse : plus un rond est gros, plus tu y vas. Touche-le pour en savoir plus. Le même endroit écrit autrement ne fait plus qu'une ligne. Une course ou un match à la télé ne compte pas comme un lieu visité, sauf si tu dis que tu y vas."),
  ("À la télé", PRO, "Allume ce filtre pour voir sur la carte les courses et les matchs que tu regardes."),
  ("Avec qui tu étais", "", "Suivi et Ton mois te disent qui tu as vu, quand et où. Un prénom dans un titre ne suffit pas : Pulse compte tes invités, et les titres comme « Déjeuner avec Emma »."),
  ("Tes moments libres", "", "Sur ton écran d'accueil : quand tu es libre cette semaine, et où il reste de la place dans les cinq prochaines."),
  ("Temps de vol", "", "Pour un rendez-vous loin de chez toi, l'onglet Avion estime la durée du vol."),
  ("L'année en un coup d'œil", "", "Tes congés et les jours fériés se voient sans ouvrir un seul mois. Les jours fériés sont en orange."),
  ("Le titre change de vue", "iPhone", "Plus besoin de chercher Jour, Semaine ou Mois : tout est sous le titre de l'agenda. Touche le titre : tu choisis ta vue. Reste appuyé : tu choisis le mois et l'année."),
  ("Un rendez-vous en un geste", "iPhone", "Le + ouvre tout de suite un nouvel événement. Le reste est à un appui long. Reste appuyé : notes, rappels, anniversaires et les autres actions rapides. Avant, c'était l'inverse. Les deux gestes ont échangé leur place."),
  ("Le détail au passage", "iPad · Mac", "Passe la souris ou l'Apple Pencil sur un rendez-vous : sa fiche s'affiche à côté. Clique pour l'ouvrir en entier."),
  ("Pulse range pour toi", "", "Pulse repère ce qui revient dans ton agenda et te propose une catégorie. Rien ne bouge sans ton accord."),
  ("Une recherche plus souple", "", "Majuscules, accents, petites fautes : elle trouve quand même."),
  ("Modifier en masse", "", "Renomme, change de catégorie ou supprime plusieurs rendez-vous, depuis la loupe ou Lieux. Remplace un mot dans plusieurs rendez-vous d'un coup, ou efface-le."),
  ("Importer depuis fichier", "", "Un fichier .ics avec plusieurs rendez-vous s'importe en entier, sans doublon."),
  ("Notes", "", "Crée des sous-dossiers dans tes dossiers."),
  ("Collections", "", "Tes abonnements affichent le logo du service."),
 ]),
 dict(v="2.3.18", iso="2026-12-16", date="16 décembre 2026", dev="iPhone · iPad · Mac (2.4.0) · Apple Watch",
  t="Le sport entre dans ton agenda, et le Mois change de visage.", img="month", items=[
  ("Sport", PRO, "Choisis tes sports parmi 39 et planifie ta semaine : tes séances se placent dans ton agenda. Séance guidée : séries, poids et repos pour la musculation ; distance, temps et allure pour la course, la marche, le vélo et la natation."),
  ("Page de calendrier", "", "Le jour choisi s'affiche comme une page de calendrier."),
  ("La journée en grand", "iPhone", "Appui long sur une date : toute la journée en grand, avec l'heure de départ, les personnes et le temps libre."),
  ("Infos sous le rendez-vous", "", "Sous tes rendez-vous : l'heure de départ, les personnes, la visio à rejoindre et les choses à apporter."),
  ("Alertes longtemps à l'avance", "", "Alertes jusqu'à 30 jours avant, ou au délai de ton choix."),
  ("Aujourd'hui", "iPad · Mac", "Ton prochain rendez-vous en tête, chaque rendez-vous en grand avec la météo, le trajet, les personnes et la note, et demain en aperçu."),
 ]),
 dict(v="2.3.17", iso="2026-12-14", date="14 décembre 2026", dev="iPhone · iPad · Mac",
  t="Tes rappels rejoignent tes widgets.", items=[
  ("Widgets", "", "Tes rappels s'affichent dans tes widgets avec tes rendez-vous : touche le rond pour en cocher un sans ouvrir Pulse (iOS 17 ou macOS 14 minimum)."),
  ("Trajet en direct", PRO, "Sur l'écran verrouillé, dans la Dynamic Island et sur l'écran Direction : heure d'arrivée, avance ou retard, et le chemin jusqu'au drapeau d'arrivée. Il se lance même quand tu pars déjà en retard."),
  ("Prévisions sur 10 jours", PRO, "La météo des 10 prochains jours, avec la courbe de chaque journée."),
  ("Icône de l'app", PRO, "Plus de 40 icônes, chacune en clair et en sombre, en quatre familles : Pulse, Date, Couleurs et Pays. La famille Date montre une date, la famille Pays les couleurs de 26 pays."),
  ("Pourquoi ton score bouge", "", "Dans Évolution Pulse, ses deux plus grandes raisons et ses quatre vraies parts. Touche un jour pour voir son détail : rendez-vous faits ou non, priorités, séances Focus."),
 ]),
 dict(v="2.3.15", iso="2026-12-09", date="9 décembre 2026", dev="iPhone · iPad · Mac (2.3.16)",
  t="Cinq modules pour les papiers, les voyages et la santé.", items=[
  (["Voyages","Rendez-vous santé","Entretien","Classe"], PRO, "Photographie un billet, retrouve les contrôles à reprendre, suis la voiture et la maison, ou range tes cours en semaines A et B."),
  ("Papiers", "", "Passeport, carte d'identité, permis, garanties : tu photographies le document, Pulse lit la date d'expiration et te prévient assez tôt pour refaire la démarche."),
  ("Rendez-vous privé", "", "Son titre et son lieu sont masqués dans les widgets, les notifications et sur la montre."),
  ("Annuler sans supprimer", "", "Le rendez-vous reste dans l'agenda, barré, et tu peux le rétablir."),
  ("Bloquer mes créneaux", "", "Tes rendez-vous pro apparaissent en « Occupé » dans un calendrier partagé, sans titre ni lieu, sur les 30 prochains jours. Tes proches voient quand tu es pris."),
 ]),
 dict(v="2.3.14", iso="2026-12-06", date="6 décembre 2026", dev="iPhone · iPad · Mac",
  t="Des rappels faits pour être vraiment terminés.", items=[
  ("Sous-tâches", "", "Découpe un rappel en étapes à cocher une à une."),
  ("Ma journée", "", "Réunis les rappels que tu veux faire aujourd'hui, quelle que soit leur date."),
  ("Répéter après l'avoir fait", "", "« 3 mois après l'avoir fait » : le suivant part du jour où tu coches."),
  ("Essayer en direct", "", "Un thème s'applique sur ton vrai agenda, puis Appliquer ou Annuler."),
  ("Historique d'un suivi", PRO, "Deux mois en calendrier, ta meilleure série et le jour de la semaine le plus fragile."),
 ]),
]
e = lambda s: html.escape(s, quote=False)
def phone(n):
    return ('<div class="af-art cl-art"><div class="af-phone" aria-hidden="true"><div class="iphone"><div class="iphone-buttons-left"></div><div class="iphone-volume2"></div><div class="iphone-buttons-right"></div><div class="iphone-screen"><div class="iphone-notch"></div>'
            f'<img class="screen-photo" src="/assets/screens/{n}.jpg?v=17" alt="" decoding="async"/></div></div></div></div>')
def tag(p):
    return "" if not p else '<span class="af-tag af-pro">Pro</span>' if p == PRO else f'<span class="af-dev">{p}</span>'
def nom(a):
    return " · ".join(f"<span>{e(z)}</span>" for z in ([a] if isinstance(a, str) else a))
# Grande image sous une nouveauté, par son nom.
IMG = {"Tes moments libres": '<figure class="af-widgets cl-wide"><img class="screen-alpha" src="/assets/screens/widgetsdec.webp?v=17" width="2368" height="1628" alt="" loading="lazy" decoding="async"/></figure><p class="cl-all"><a href="/features/#widgets">Voir tous les widgets</a></p>'}
def ver(x):
    it = "".join(f'<li><h3><span>{nom(a)}</span>{tag(p)}</h3><p>{e(d)}</p>{IMG.get(a, "") if isinstance(a, str) else ""}</li>' for a,p,d in x["items"])
    i = x["v"].replace(".","-")
    return (f'<article class="cl-ver{" cl-hasart" if x.get("img") else ""}" id="v{i}" aria-labelledby="t{i}">'
            f'<div class="cl-side"><p class="cl-num">{x["v"]}</p><p class="cl-date"><time datetime="{x["iso"]}">{e(x["date"])}</time></p><p class="cl-dev">{e(x["dev"])}</p></div>'
            f'<div class="cl-main"><h2 id="t{i}">{e(x["t"])}</h2><ul class="cl-list">{it}</ul></div>{phone(x["img"]) if x.get("img") else ""}</article>')
s = (R/"features/index.html").read_text(encoding="utf-8")
T = "Nouveautés · Pulse Calendar"
D = "Pulse s'améliore presque chaque semaine. Voici ce qui a vraiment changé, version après version."
head = s[:s.index('<script type="application/ld+json">')]
head = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", head)
head = re.sub(r'(<meta (?:name|property)="(?:og:)?description" content=")[^"]*', lambda m: m[1]+D, head)
head = re.sub(r'(property="og:title" content=")[^"]*', lambda m: m[1]+"Quoi de neuf dans Pulse", head)
head = head.replace("https://pulsecalendar.app/features/", "https://pulsecalendar.app/changelog/")
head = re.sub(r"<!-- Page « Toutes les fonctions ».*?-->", "<!-- Page « Nouveautés », générée par tools/build_changelog.py -->", head, flags=re.S)
head, n = re.subn(r'(<link rel="stylesheet" href="/shared/all-features\.css\?v=\d+"/>)', r'\1\n<link rel="stylesheet" href="/shared/changelog.css?v=2"/>', head)
assert n == 1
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
<p class="cl-more"><a href="/features/">Toutes les fonctions</a> · <a href="mailto:contact@pulsecalendar.app">Écris-nous.</a></p>
</main>

'''
(R/"changelog/index.html").write_text(head+"</head>\n<body class=\"af-page cl-page\">\n"+nav+"\n\n"+body+end, encoding="utf-8")
print("ok", len(V), "versions")
