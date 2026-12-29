"""G2, Chapter 2, fig:g2-02-grooves. What stands on the two edges of the pairs, on the coordinates of 1BNA, and the row of signs of each of the four pairs."""

import numpy as np

from _g2_02 import BASE, FAINT, GREY, bonds, fill, flat_pair, inch, rings, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.55
S = 1.50
MAJOR = {"AT": (("A", "N7", "takes"), ("A", "N6", "gives"), ("T", "O4", "takes"), ("T", "C7", "methyl")),
         "GC": (("G", "N7", "takes"), ("G", "O6", "takes"), ("C", "N4", "gives"), ("C", "C5", "plain"))}
MINOR = {"AT": (("A", "N3", "takes"), ("A", "C2", "plain"), ("T", "O2", "takes")),
         "GC": (("G", "N3", "takes"), ("G", "N2", "gives"), ("C", "O2", "takes"))}


def sign(c, p, kind, r=0.068):
    x, y = p
    if kind == "takes":
        c.circle((x, y), r, fill="white", color="ink", width=1.3)
    elif kind == "gives":
        c.circle((x, y), r, fill="ink", color="ink", width=1.3)
    elif kind == "methyl":
        c.path([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], closed=True, fill=tint("ink", 0.55), color="ink", width=1.0)
    else:
        c.path([(x - r, y), (x + r, y)], color="ink", width=1.3)


@figure("g2-02-grooves", size=(W, H), aspect="equal",
        alt=("Above, an A-T pair and a G-C pair with signs on their edges, the major groove above and the minor groove below. Open circle: "
        "takes a hydrogen. Filled circle: gives one. Square: methyl group. Dash: plain hydrogen. Below, a table of the signs. Major "
        "groove: A-T open, filled, open, square; T-A square, open, filled, open; G-C open, open, filled, dash; C-G dash, filled, open, "
        "open. Minor groove: A-T and T-A open, dash, open; G-C and C-G open, filled, open."))
def grooves(c):
    inch(c, W, H)
    for n, x, key in ((5, 1.32, "AT"), (10, 3.97, "GC")):
        pair = flat_pair(n)
        assert pair[0][1] + pair[1][1] == key
        at = {b: a for a, b in pair}

        def q(p, x=x):
            return np.array([x, 2.40]) + S * np.asarray(p)
        for a, b in pair:
            for r in rings(a):
                c.path([q(a[k]) for k in r], closed=True, fill=fill(b, 0.72), color=fill(b, 0.72), width=0.4)
            for a1, a2 in bonds(a):
                c.path([q(a[a1]), q(a[a2])], color=GREY if "C1'" in (a1, a2) else tint(BASE[b], 0.30), width=1.5)
            c.circle(q(a["C1'"]), 0.045, fill=GREY, color="ink", width=0.6)
            c.text(q(np.mean([a[k] for k in rings(a)[0]], axis=0)), r"\strut\textbf{" + b + "}", pos="center")
        for b, k, kind in MAJOR[key] + MINOR[key]:
            p = q(at[b][k])
            if kind == "plain":                                 # the hydrogen stands outside its carbon
                mid = q(np.mean([at[b][j] for j in rings(at[b])[0]], axis=0))
                p = p + 0.10 * (p - mid) / np.linalg.norm(p - mid)
            sign(c, p, kind)
        say(c, x, 3.38, "major groove")
        say(c, x, 1.93, "minor groove")
    # the rows of signs
    left, col = 1.10, 1.06
    for k, name in enumerate(("AT", "TA", "GC", "CG")):
        x = left + col * (k + 0.5)
        c.path([(x - 0.49, 0.42), (x + 0.49, 0.42), (x + 0.49, 1.56), (x - 0.49, 1.56)], closed=True, fill=FAINT, color=FAINT, width=0.3)
        c.text((x, 1.40), r"\strut\textbf{" + name[0] + "-" + name[1] + "}", pos="center")
        for y, table in ((1.06, MAJOR), (0.66, MINOR)):
            kinds = [s[2] for s in (table[name] if name in table else table[name[::-1]][::-1])]
            for j, kind in enumerate(kinds):
                sign(c, (x + 0.22 * (j - (len(kinds) - 1) / 2), y), kind, 0.075)
    say(c, 0.04, 1.06, "major", "right")
    say(c, 0.04, 0.66, "minor", "right")
    for x, kind, words in ((0.12, "takes", "takes H"), (1.36, "gives", "gives H"), (2.62, "methyl", "methyl group"), (4.18, "plain", "plain H")):
        sign(c, (x, 0.13), kind)
        say(c, x + 0.12, 0.13, words, "right")
