#!/usr/bin/env python3
"""Image de la rubrique Lieux (/features/), une par langue : l'iPad et l'iPhone, tels quels (la mention « Plans » reste).
Usage : python3 tools/make_lieux_image.py <AppStore/screenshots/nb_240_raw>  → assets/screens/[<langue>/]lieux.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parent.parent; SRC = Path(sys.argv[1])
NOM = {"ar-SA":"ar","de-DE":"de","en-GB":"","en-US":"en-US","es-ES":"es","fr-FR":"fr","nl-NL":"nl","no":"nb","es-MX":None}
H, B, G, BORD = 1480, 70, 64, 16; BG = (236, 236, 241)
def device(im, img, x, r):
    w = round(img.width*H/img.height); box = (x, B, x+w, B+H)
    out = (box[0]-BORD, box[1]-BORD, box[2]+BORD, box[3]+BORD)
    sh = Image.new("L", im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((out[0], out[1]+14, out[2], out[3]+14), r+BORD, fill=70)
    im.paste((30, 32, 45), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)))
    def mask(a, rr):
        s = ((a[2]-a[0])*2, (a[3]-a[1])*2); m = Image.new("L", s, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s[0]-1, s[1]-1), rr*2, fill=255)
        return m.resize((s[0]//2, s[1]//2), Image.LANCZOS)
    im.paste((17, 17, 19), out, mask(out, r+BORD))
    im.paste(img.convert("RGB").resize((w, H), Image.LANCZOS), box[:2], mask(box, r))
    return x+w
for d in sorted(SRC.iterdir()):
    l = NOM.get(d.name, d.name)
    if l is None or not (d/"ipad-places.png").exists(): continue
    pad, tel = Image.open(d/"ipad-places.png"), Image.open(d/"iphone-places.png")
    W = round(pad.width*H/pad.height)+round(tel.width*H/tel.height)+2*B+G+2*BORD
    im = Image.new("RGB", (W, H+2*B), BG)
    device(im, tel, device(im, pad, B, 34)+G+2*BORD-BORD, 96)
    out = R/"assets/screens"/l/"lieux.jpg"; assert out.parent.is_dir(), out
    im.save(out, quality=82, optimize=True, progressive=True); print(l or "en", im.size, round(out.stat().st_size/1024), "Ko")
