# tools

Checks to run from the repository root after editing a chapter.

    python tools/chk.py index.html chapters/ch*.html     # tag balance, TH/EN parity
    python tools/mathchk.py chapters/ch*.html            # double scripts, unbalanced braces
    python tools/audit_figs.py                           # loop diagrams: arrows vs labels

`chk.py` counts `data-lang-th` against `data-lang-en`; they must be equal in every
file, since every string is duplicated for the CSS language switch.

`mathchk.py` expands the macros defined in `js/math.js` before checking, so keep
its `MAC` table in step with that file.

`audit_figs.py` finds every SVG that looks like a control loop and lists how many
arrows it draws against the LaTeX labels that follow it. Arrows may legitimately
outnumber labels — a fan-out carries one signal along several lines, and the two
segments of a feedback path share one label — but a loop diagram with far fewer
labels than arrows has signals nobody has named.
