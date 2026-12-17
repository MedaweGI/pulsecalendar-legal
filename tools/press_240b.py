#!/usr/bin/env python3
"""17/12/2026 : kit presse 2.4.0 complété (À la télé, sous-dossiers, images de Lieux et des widgets). Se relance sans doubler."""
import zipfile
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; A = R/"press/assets"; SH = A/"screenshots"; SC = R/"assets/screens"
EN = ("a race or a match you watch on TV doesn't count as a place you visited unless you say so.",
      " The On TV filter shows the circuits and stadiums of what you watch.", "you can rename, recategorize or delete several at once.", " Notes now take subfolders.")
FR = ("une course ou un match à la télé ne compte pas comme un lieu visité, sauf si tu dis que tu y vas.",
      " Le filtre À la télé montre les circuits et les stades de ce que tu regardes.", None, " Les notes se rangent en sous-dossiers.")
def add(s, after, text):
    if text in s: return s
    assert s.count(after) == 1, (s.count(after), after); return s.replace(after, after + text)
p = R/"press/index.html"; s = p.read_text()
import re
for f, T in (("press-release-en.md", EN), ("press-release-fr.md", FR)):
    m = (A/f).read_text(); m = add(m, T[0], T[1]); s = add(s, T[0], T[1])
    end = T[2] or re.search(r"[^.]*(?:supprimer|en même temps|d'un coup|à la fois)[^.]*\.", m)[0].strip()
    m = add(m, end, T[3]); s = add(s, end, T[3]); (A/f).write_text(m)
for l, d in (("en", SC), ("fr", SC/"fr")):
    for n, src in (("14-places", "lieux"), ("15-widgets", "widgetsdec")):
        im = Image.open(d/f"{src}.jpg").convert("RGB"); im.thumbnail((2000, 2000)); im.save(SH/f"{n}{'' if l=='en' else '-fr'}.jpg", quality=86, optimize=True, progressive=True)
if "14-places" not in s:
    a = '<section class="wrap"><h2>Screenshots &middot; iPad &amp; Mac</h2></section>'; assert a in s
    s = s.replace(a, '<section class="wrap"><h2>New in 2.4.0 &middot; Places and widgets</h2></section>\n<div class="gal">\n  <img src="assets/screenshots/14-places.jpg?v=1" alt="Places on iPad and iPhone" loading="lazy"><img src="assets/screenshots/15-widgets.jpg?v=1" alt="Home Screen and Lock Screen widgets" loading="lazy">\n</div>\n' + a)
s = s.replace(".md?v=9", ".md?v=10").replace("press-kit.zip?v=13", "press-kit.zip?v=14"); p.write_text(s)
z = R/"press/pulsecalendar-press-kit.zip"; new = z.with_suffix(".new")
with zipfile.ZipFile(z) as a: names = [i.filename for i in a.infolist()]
for n in ("14-places", "14-places-fr", "15-widgets", "15-widgets-fr"):
    if f"screenshots/{n}.jpg" not in names: names.append(f"screenshots/{n}.jpg")
with zipfile.ZipFile(new, "w", zipfile.ZIP_DEFLATED) as b:
    for n in names: b.write(A/n, n)
new.replace(z); print("presse ok", len(names))
