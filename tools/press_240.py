#!/usr/bin/env python3
"""Dossier de presse et llms.txt en 2.4.0 (17/12/2026). Une seule exécution, depuis la 2.3.18."""
import re, html, pathlib, zipfile
R = pathlib.Path(__file__).resolve().parent.parent; A = R/"press/assets"
EN = [
"brings Places, included in Pulse Pro. The addresses of your past appointments appear on a map, with their names. Pick a category, such as restaurants or health, and the map follows. In Analysis, the bigger the circle, the more often you go: tap one to learn more. The same place written two different ways counts as one, and a race or a match you watch on TV doesn't count as a place you visited unless you say so.",
"Pulse also tells you who you were with, when and where, from your guests and from titles such as \"Lunch with Emma\". Two new widgets show your free time: one for this week, the other for the next five. In Year, your time off and public holidays stand out without opening a single month. For an appointment far from home, the flight tab gives an estimated flight time. Search finds an appointment despite capitals, accents and small typos, and you can rename, recategorize or delete several at once. On iPad and Mac, move the pointer or Apple Pencil over an appointment and its details appear beside it.",
"It builds on 2.3.18, which brought Workouts, a module with 39 sports and guided workouts, and a Month where the selected day looks like a calendar page. On Mac, 2.4.0 includes everything from 2.3.18."]
FR = [
"apporte Lieux, compris dans Pulse Pro. Les adresses de tes rendez-vous passés se posent sur une carte, avec leur nom. Choisis une catégorie, comme les restaurants ou la santé, et la carte suit. Dans Analyse, plus un rond est gros, plus tu y vas : touche-le pour en savoir plus. Le même endroit écrit de deux façons ne compte qu'une fois, et une course ou un match à la télé ne compte pas comme un lieu visité, sauf si tu dis que tu y vas.",
"Pulse te dit aussi avec qui tu étais, quand et où, d'après tes invités et des titres comme « Déjeuner avec Emma ». Deux nouveaux widgets montrent tes moments libres : l'un cette semaine, l'autre les cinq prochaines. Dans l'Année, tes congés et les jours fériés se voient sans ouvrir un seul mois. Pour un rendez-vous loin de chez toi, l'onglet Avion estime la durée du vol. La recherche trouve malgré les majuscules, les accents et les petites fautes, et tu peux renommer, reclasser ou supprimer plusieurs rendez-vous d'un coup. Sur iPad et Mac, passe la souris ou l'Apple Pencil sur un rendez-vous : sa fiche s'affiche à côté.",
"La 2.4.0 s'ajoute à la 2.3.18, qui a apporté Sport, un module avec 39 sports et des séances guidées, et un Mois où le jour choisi s'affiche comme une page de calendrier. Sur Mac, la 2.4.0 comprend toutes les nouveautés de la 2.3.18."]
def md(f, T, lead, stop):
    p = A/f; s = p.read_text(); assert "2.4.0" not in s
    i = s.index(lead); j = s.index(stop)
    s = s[:i].replace("2.3.18", "2.4.0") + ("Version 2.4.0 " if lead[0] == "V" else "La version 2.4.0 ") + "\n\n".join(T) + "\n\n" + s[j:]
    p.write_text(s)
md("press-release-en.md", EN, "Version 2.3.18 brings", "### What Pulse does")
md("press-release-fr.md", FR, "La version 2.3.18 apporte", "### Ce que fait Pulse")
for f in ("fact-sheet-en.md", "fact-sheet-fr.md"):
    p = A/f; p.write_text(p.read_text().replace("2.3.18", "2.4.0"))
p = R/"press/index.html"; s = p.read_text()
for T, when in ((EN, "December 2026."), (FR, "Décembre 2026.")):
    s, n = re.subn(r'<p class="lead"><strong>Pulse Calendar 2\.3\.18</strong>.*?<em>' + re.escape(when) + '</em></p>',
        lambda m: '<p class="lead"><strong>Pulse Calendar 2.4.0</strong> ' + html.escape(" ".join(T), quote=False) + f' <em>{when}</em></p>', s, flags=re.S); assert n == 1
s = s.replace("<td>2.3.18,", "<td>2.4.0,").replace("version &middot; 2.3.18", "version &middot; 2.4.0")
s = re.sub(r"(press-release-(?:en|fr)\.md\?v=)8", r"\g<1>9", s); s = re.sub(r"(fact-sheet-(?:en|fr)\.md\?v=)(\d+)", lambda m: m[1]+str(int(m[2])+1), s); s = s.replace("press-kit.zip?v=12", "press-kit.zip?v=13")
p.write_text(s)
p = R/"llms.txt"; s = p.read_text(); assert "2.4.0" not in s
L = ("- New version 2.4.0 (December 2026): Places (Pulse Pro), the addresses of your past appointments on a map with their names, filtered by category, and an Analysis where the bigger the circle, the more often you go; who you were with, when and where; a widget for your free time this week and the next five; estimated flight times; time off and public holidays visible in Year; search that tolerates capitals, accents and typos; rename, recategorize, delete or replace a word in several appointments at once; .ics files with several appointments imported in full, without duplicates; service logos on subscriptions in Collections. On iPhone, tap the title to change view and tap + to create an event right away. On iPad and Mac, hover over an appointment to see its details. On Mac, 2.4.0 also brings everything from 2.3.18.\n")
s = s.replace("- New version 2.3.18 (", L + "- Version 2.3.18 (", 1); assert L in s; p.write_text(s)
z = R/"press/pulsecalendar-press-kit.zip"; new = z.with_suffix(".new")
with zipfile.ZipFile(z) as a, zipfile.ZipFile(new, "w", zipfile.ZIP_DEFLATED) as b:
    for i in a.infolist():
        b.writestr(i.filename, (A/i.filename).read_bytes() if i.filename.endswith(".md") else a.read(i))
new.replace(z)
p = R/"tools/build_changelog.py"; s = p.read_text()
s = s.replace('dev="iPhone · iPad · Mac · Apple Watch",\n  t="Le sport', 'dev="iPhone · iPad · Mac (2.4.0) · Apple Watch",\n  t="Le sport'); assert "Mac (2.4.0)" in s; p.write_text(s)
