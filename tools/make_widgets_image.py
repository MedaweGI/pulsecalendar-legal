#!/usr/bin/env python3
"""Image de la rubrique Widgets (/features/), une par langue, à partir des VRAIS widgets rendus par le banc d'essai.
Usage : python3 tools/make_widgets_image.py <dossier des rendus> [langues…]  → assets/screens/[<langue>/]widgetsdec.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; SRC = Path(sys.argv[1]); only = sys.argv[2:]
K = 2; G, B = 22, 32; BG = (236, 236, 241); L, M, S, H = 382, 364, 170, 76
def px(v): return round(v*K)
def card(im, img, x, y, w, h, dark=False):
    box = (px(x), px(y), px(x+w), px(y+h)); size = (box[2]-box[0], box[3]-box[1])
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1]+px(6), box[2], box[3]+px(6)), px(24), fill=38)
    im.paste((30, 32, 45), (0, 0), sh.filter(ImageFilter.GaussianBlur(px(10))))
    m = Image.new("L", (size[0]*2, size[1]*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0]*2-1, size[1]*2-1), px(24)*2, fill=255)
    im.paste(img.convert("RGB").resize(size, Image.LANCZOS) if img else Image.new("RGB", size, (28, 29, 34)), box[:2], m.resize(size, Image.LANCZOS))
def build(d):
    o = lambda n: Image.open(d/f"{n}.png")
    im = Image.new("RGB", (px(2*B+3*M+2*G), px(2*B+L+2*S+2*G)), BG); X = [B+i*(M+G) for i in range(3)]; y = B
    for n, x in zip(("dayagenda", "avail", "density"), X): card(im, o(n), x, y, M, L)
    y += L+G
    card(im, o("agenda"), X[0], y, M, S); card(im, o("birthdays"), X[1], y, M, S)
    card(im, o("icon"), X[2], y, S, S); card(im, o("upcoming"), X[2]+M-S, y, S, S)
    y += S+G
    card(im, o("month"), X[0], y, S, S); card(im, o("seasons"), X[0]+M-S, y, S, S)
    W = 2*M+G; card(im, None, X[1], y, W, S); names = ("lock-next", "lock-upcoming", "lock-weeks", "lock-battery"); w = 160; h = w*H/172; gap = (W-4*w)/5
    for i, n in enumerate(names):
        l = o(n).convert("RGBA").resize((px(w), px(h)), Image.LANCZOS); im.paste(l, (px(X[1]+gap+i*(w+gap)), px(y+(S-h)/2)), l)
    return im
for d in sorted(SRC.iterdir()):
    l = d.name
    if not (d/"density.png").exists() or (only and l not in only): continue
    out = R/"assets/screens"/("" if l == "en" else l); assert out.is_dir(), out
    build(d).save(out/"widgetsdec.jpg", quality=84, optimize=True, progressive=True)
    print(l, round((out/"widgetsdec.jpg").stat().st_size/1024), "Ko")
