# -*- coding: utf-8 -*-
import io, re, sys
MAC = {r"\deg": "{}^{\\circ}", r"\dd": "\\mathrm{d}",
       r"\ysp": "y_{\\mathrm{sp}}", r"\ypv": "y_{\\mathrm{pv}}",
       r"\Ysp": "Y_{\\mathrm{sp}}", r"\Ypv": "Y_{\\mathrm{pv}}"}
def expand(t):
    for k, v in MAC.items(): t = t.replace(k, v)
    return t
bad = 0
for f in sys.argv[1:]:
    s = io.open(f, encoding="utf-8").read()
    chunks = [(m.start(), m.group(1)) for m in re.finditer(r"\\\((.+?)\\\)", s, re.S)]
    chunks += [(m.start(), m.group(1)) for m in re.finditer(r"\$\$(.+?)\$\$", s, re.S)]
    for pos, c in chunks:
        line = s.count("\n", 0, pos) + 1
        e = expand(c)
        if e.count("{") != e.count("}"):
            print("%s:%d unbalanced braces: %s" % (f, line, c[:70])); bad += 1
        for op in ("^", "_"):
            for m in re.finditer(re.escape(op) + r"(\{[^{}]*\}|\\?[A-Za-z0-9])\s*" + re.escape(op), e):
                print("%s:%d double %s: %s" % (f, line, op, e[max(0,m.start()-18):m.end()+10])); bad += 1
print("math problems: %d" % bad)
