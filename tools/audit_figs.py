# -*- coding: utf-8 -*-
import io, re, sys, glob
BLOCKWORDS = [u'\u0e15\u0e31\u0e27\u0e04\u0e27\u0e1a\u0e04\u0e38\u0e21', u'\u0e04\u0e2d\u0e19\u0e42\u0e17\u0e23\u0e25\u0e40\u0e25\u0e2d\u0e23\u0e4c',
              u'\u0e41\u0e2d\u0e04\u0e0a\u0e39\u0e40\u0e2d\u0e40\u0e15\u0e2d\u0e23\u0e4c', u'\u0e40\u0e0b\u0e19\u0e40\u0e0b\u0e2d\u0e23\u0e4c',
              u'\u0e01\u0e23\u0e30\u0e1a\u0e27\u0e19\u0e01\u0e32\u0e23', u'Controller', u'Actuator', u'Sensor', u'Process']
for f in sorted(glob.glob("chapters/ch*.html")):
    s = io.open(f, encoding="utf-8").read()
    # every <svg ...> ... </svg> inside the article
    for m in re.finditer(r'<svg\b.*?</svg>', s, re.S):
        svg = m.group(0)
        line = s.count("\n", 0, m.start()) + 1
        hits = [w for w in BLOCKWORDS if w in svg]
        looks_like_loop = (u'\u03a3' in svg) or len(hits) >= 2
        if not looks_like_loop:
            continue
        # arrows = line/path elements carrying a marker-end
        arrows = len(re.findall(r'marker-end=', svg))
        # labels that belong to this svg: the fig-label spans that follow it,
        # up to the next <svg or the end of the figure
        tail = s[m.end(): m.end() + 4000]
        tail = tail.split('<svg')[0]
        labels = re.findall(r'class="fig-label[^"]*"[^>]*>\\\( (.+?) \\\)', tail)
        sig = [L for L in labels if not re.match(r'^\\?[A-Z]|^K_|^G_|^C\(|^H\(', L)]
        print("%-20s line %-5d arrows=%-3d labels=%-3d  %s"
              % (f, line, arrows, len(labels), ", ".join(labels) if labels else "<<< NO LABELS"))
