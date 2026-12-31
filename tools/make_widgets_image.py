#!/usr/bin/env python3
"""Image de la rubrique Widgets (/features/), une par langue, à partir des VRAIS widgets rendus par le banc d'essai,
sans fond depuis le 17/12/2026 : le blanc de la page, ou le sombre (demande de Mehdi, plus de panneau gris).
Usage : python3 tools/make_widgets_image.py <dossier des rendus> [langues…]  → assets/screens/[<langue>/]widgetsdec.webp, et widgetsdec.jpg sur blanc pour le kit presse (en, fr)
SOMBRE=1 : rendus sombres → widgetsdec-dark.webp, contour discret (31/12/2026)."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; SRC = Path(sys.argv[1]); only = sys.argv[2:]
SOMBRE = os.environ.get("SOMBRE") == "1"; NOM = "widgetsdec-dark" if SOMBRE else "widgetsdec"
CONTOUR = (62, 62, 67, 255) if SOMBRE else (222, 222, 226, 255)
K = 2; G, B = 22, 24; L, M, S, H = 382, 364, 170, 76
def px(v): return round(v*K)
def card(im, img, x, y, w, h, dark=False):
    box = (px(x), px(y), px(x+w), px(y+h)); size = (box[2]-box[0], box[3]-box[1])
    r = px(24); ombre = Image.new("L", im.size, 0); ImageDraw.Draw(ombre).rounded_rectangle((box[0], box[1]+px(5), box[2], box[3]+px(5)), r, fill=44)
    o = Image.new("RGBA", im.size, (30, 32, 45, 0)); o.putalpha(ombre.filter(ImageFilter.GaussianBlur(px(9)))); im.alpha_composite(o)
    def forme(k):   # coins ronds lissés ; k : contour d'un demi-point, pour qu'une carte blanche se lise sur du blanc
        m = Image.new("L", ((size[0]+2*k)*2, (size[1]+2*k)*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width-1, m.height-1), (r+k)*2, fill=255)
        return m.resize((m.width//2, m.height//2), Image.LANCZOS)
    c = Image.new("RGBA", (size[0]+4, size[1]+4), CONTOUR); c.putalpha(forme(2)); im.alpha_composite(c, (box[0]-2, box[1]-2))
    f = (img.convert("RGB").resize(size, Image.LANCZOS) if img else Image.new("RGB", size, (28, 29, 34))).convert("RGBA"); f.putalpha(forme(0)); im.alpha_composite(f, box[:2])
def build(d):
    o = lambda n: Image.open(d/f"{n}.png")
    im = Image.new("RGBA", (px(2*B+3*M+2*G), px(2*B+L+2*S+2*G)), (30, 32, 45, 0)); X = [B+i*(M+G) for i in range(3)]; y = B
    for n, x in zip(("dayagenda", "avail", "density"), X): card(im, o(n), x, y, M, L)
    y += L+G
    card(im, o("agenda"), X[0], y, M, S); card(im, o("birthdays"), X[1], y, M, S)
    card(im, o("icon"), X[2], y, S, S); card(im, o("upcoming"), X[2]+M-S, y, S, S)
    y += S+G
    card(im, o("month"), X[0], y, S, S); card(im, o("seasons"), X[0]+M-S, y, S, S)
    W = 2*M+G; card(im, None, X[1], y, W, S); names = ("lock-next", "lock-upcoming", "lock-weeks", "lock-battery"); w = 160; h = w*H/172; gap = (W-4*w)/5
    for i, n in enumerate(names):
        l = o(n).convert("RGBA").resize((px(w), px(h)), Image.LANCZOS); im.alpha_composite(l, (px(X[1]+gap+i*(w+gap)), px(y+(S-h)/2)))
    return im
for d in sorted(SRC.iterdir()):
    l = d.name
    if not (d/"density.png").exists() or (only and l not in only): continue
    out = R/"assets/screens"/("" if l == "en" else l); assert out.is_dir(), out
    im = build(d); im.save(out/f"{NOM}.webp", "WEBP", quality=86, method=6); print(l, im.size, round((out/f"{NOM}.webp").stat().st_size/1024), "Ko")
    if l in ("en", "fr") and not SOMBRE:
        b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); b.convert("RGB").save(out/"widgetsdec.jpg", quality=86, optimize=True, progressive=True)
