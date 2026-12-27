#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pulse 2.5.0, 27/12/2026 : dates lunaire et hégirienne dans les nouveautés. 34 langues. Lancé une fois."""
import json, re, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
rd = lambda p: (R/p).read_text(encoding="utf-8")
def wr(p, s): (R/p).write_text(s, encoding="utf-8")
s = rd("tools/build_changelog.py"); assert "Dates lunaire" not in s, "déjà fait"
src = rd("shared/i18n-data.js"); a, b = src.index("{"), src.rindex("}")+1; D = json.loads(src[a:b])
N = json.load(open(sys.argv[1], encoding="utf-8"))
ASC = {"en":"en-US","de":"de-DE","es":"es-ES","ar":"ar-SA","nl":"nl-NL","nb":"no","fr":"fr-FR"}
def ligne(l):
    x = N[ASC.get(l, l)].split("\n\n")[1].split("\n")[-2][2:]
    return re.match(r"(.+?)\s?(?:: |：)(.+)", x).groups()
t, p = ligne("fr"); assert t == "Dates lunaire et hégirienne", t
for l in D:
    if l == "en-US": continue
    t2, p2 = ligne(l); D[l][t] = t2; D[l][p] = p2
wr("shared/i18n-data.js", src[:a]+json.dumps(D, ensure_ascii=False, indent=1)+src[b:])
m = re.search(r'  \("Neuf pays de plus".*\n', s); q = lambda x: json.dumps(x, ensure_ascii=False)
wr("tools/build_changelog.py", s[:m.end()]+f'  ({q(t)}, "", {q(p)}),\n'+s[m.end():])
print(len(D), t, "|", p)
