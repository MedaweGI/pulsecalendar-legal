#!/usr/bin/env python3
"""Image de la rubrique Lieux (/features/), une par langue : l'iPad et l'iPhone dans leurs vrais cadres, sans fond (page claire ou sombre)
(17/12/2026 ; la mention « Plans » de la carte reste visible).
Usage : python3 tools/make_lieux_image.py <AppStore/screenshots/nb_240_raw> [dossier de sortie] [langues…]  → assets/screens/[<langue>/]lieux.webp, et lieux.jpg sur blanc pour le kit presse (en, fr)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else R/"assets/screens"; only = sys.argv[3:]
CADRES = SRC.parent/"premium"
NOM = {"ar-SA":"ar","de-DE":"de","en-GB":"","en-US":"en-US","es-ES":"es","fr-FR":"fr","nl-NL":"nl","no":"nb","es-MX":None}
W, H = 2080, 1660; PAD, TEL = 1520, 1250   # hauteurs des appareils
def cadre(nom):
    f = Image.open(CADRES/nom).convert("RGBA"); a = f.split()[3].point(lambda p: 0 if p < 14 else 255)
    ImageDraw.floodfill(a, (f.width//2, f.height//2), 128)
    return f, a.point(lambda p: 255 if p == 128 else 0)
def appareil(c, capture, h):
    f, m = c; x0, y0, x1, y1 = m.getbbox(); l = Image.new("RGBA", f.size, (0, 0, 0, 0))
    l.paste(Image.open(capture).convert("RGB").resize((x1-x0, y1-y0), Image.LANCZOS), (x0, y0)); l.putalpha(m)
    d = Image.alpha_composite(l, f); d = d.crop(d.getbbox())
    return d.resize((round(d.width*h/d.height), h), Image.LANCZOS)
def pose(im, d, x, y):
    s = Image.new("L", im.size, 0); s.paste(d.split()[3].point(lambda p: p*46//255), (x, y+22))
    o = Image.new("RGBA", im.size, (20, 22, 32, 0)); o.putalpha(s.filter(ImageFilter.GaussianBlur(26)))
    im.alpha_composite(o); im.alpha_composite(d, (x, y))
ipad, iphone = cadre("_ipad_frame.png"), cadre("_frame.png")
for d in sorted(SRC.iterdir()):
    l = NOM.get(d.name, d.name)
    if l is None or not (d/"ipad-places.png").exists() or (only and d.name not in only): continue
    p, t = appareil(ipad, d/"ipad-places.png", PAD), appareil(iphone, d/"iphone-places.png", TEL)
    g = (W-p.width-t.width)//3; bas = 40+PAD
    im = Image.new("RGBA", (W, H), (20, 22, 32, 0)); pose(im, p, g, 40); pose(im, t, W-g-t.width, bas-TEL)
    out = OUT/l/"lieux.webp"; assert out.parent.is_dir(), out
    im.save(out, "WEBP", quality=84, method=6); print(l or "en", im.size, g, round(out.stat().st_size/1024), "Ko")
    if l in ("", "fr"):
        b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); b.convert("RGB").save(out.with_suffix(".jpg"), quality=84, optimize=True, progressive=True)
