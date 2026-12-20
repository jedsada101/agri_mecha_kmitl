# -*- coding: utf-8 -*-
import io, re, sys
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
for f in sys.argv[1:]:
    s = io.open(f, encoding="utf-8").read()
    # strip comments, script and style bodies
    s2 = re.sub(r'<link rel="icon"[^\n]*\n', "", s)
    s2 = re.sub(r"<!--.*?-->", "", s2, flags=re.S)
    s2 = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", s2, flags=re.S|re.I)
    stack, errs = [], []
    for m in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b([^>]*?)(/?)>", s2):
        close, tag, attrs, selfc = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        line = s2.count("\n", 0, m.start()) + 1
        if tag in VOID or selfc: continue
        if not close:
            stack.append((tag, line))
        else:
            if not stack: errs.append("L%d: </%s> with empty stack" % (line, tag))
            elif stack[-1][0] != tag:
                errs.append("L%d: </%s> but open is <%s> from L%d" % (line, tag, stack[-1][0], stack[-1][1]))
                stack.pop()
            else: stack.pop()
    for t, l in stack: errs.append("unclosed <%s> at L%d" % (t, l))
    th = len(re.findall(r'data-lang-th', s))
    en = len(re.findall(r'data-lang-en', s))
    print("%-24s tags:%s  th=%d en=%d %s" % (f, "OK" if not errs else "FAIL", th, en, "OK" if th==en else "<<< PARITY MISMATCH"))
    for e in errs[:12]: print("    " + e)
