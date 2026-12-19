#!/usr/bin/env python3
"""Capture de l'assistant, une par langue : <dossier>/<langue>.png (root = anglais) → assets/screens/[<langue>/]assistant.jpg, 560 × 1218.
Captures faites au simulateur avec la démo « -assistantDemo fix -assistantTexts … »."""
import sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent/"assets/screens"; n = 0
for f in sorted(Path(sys.argv[1]).glob("[a-z]*.png")):
    out = (R if f.stem == "root" else R/f.stem)/"assistant.jpg"; assert out.parent.is_dir(), out
    Image.open(f).convert("RGB").resize((560, 1218), Image.LANCZOS).save(out, quality=86, optimize=True, progressive=True); n += 1
print(n, "images")
