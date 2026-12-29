"""G2, Chapter 2, fig:g2-02-pairs. Two base pairs of 1BNA laid flat, with the same width, and what two purines or two pyrimidines would need."""

import numpy as np

from _g2_02 import BASE, GREY, block, bonds, fill, flat_pair, inch, rings, say, tint, w
from bhb.figlib import figure

W, H = w(1), 2.86
S = 1.72                    # inches in a nanometre
JOIN = {"AT": (("N6", "O4"), ("N1", "N3")), "GC": (("O6", "N4"), ("N1", "N3"), ("N2", "O2"))}


GIVES = {"AT": (0, 1), "GC": (1, 0, 0)}       # which partner gives the hydrogen: the first or the second base


@figure("g2-02-pairs", size=(W, H), aspect="equal",
        alt=("Two base pairs side by side. On the left adenine with two rings faces thymine with one ring, with two hydrogen atoms between "
        "them, each followed by a dotted line. On the right guanine faces cytosine with three hydrogen atoms between them. Under each "
        "pair an arrow measures 1.04 nanometres between the two sugar atoms. Below stand three pairs of posts at the same distance. A "
        "long and a short block fit, two long blocks are too wide, and two short blocks are too narrow."))
def pairs(c):
    inch(c, W, H)
    for n, x, flip, key in ((5, 1.36, False, "AT"), (10, 3.98, False, "GC")):
        pair = flat_pair(n, flip)
        if pair[0][1] + pair[1][1] != key:
            pair = pair[::-1]
        assert pair[0][1] + pair[1][1] == key

        def q(p, x=x):
            return np.array([x, 2.01]) + S * np.asarray(p)
        for at, b in pair:
            col = tint(BASE[b], 0.0)
            for r in rings(at):
                c.path([q(at[a]) for a in r], closed=True, fill=fill(b, 0.72), color=fill(b, 0.72), width=0.4)
            for a1, a2 in bonds(at):
                c.path([q(at[a1]), q(at[a2])], color=GREY if "C1'" in (a1, a2) else col, width=1.8)
            c.text(q(np.mean([at[a] for a in rings(at)[0]], axis=0)), r"\strut\textbf{" + b + "}", pos="center")
        for (p, r), giver in zip(JOIN[key], GIVES[key], strict=True):
            a, z = q(pair[0][0][p]), q(pair[1][0][r])
            if giver:
                a, z = z, a
            u = (z - a) / np.linalg.norm(z - a)
            h = a + 0.215 * u
            c.path([a, h], color="ink", width=1.0)
            c.path([h + 0.07 * u, z - 0.07 * u], color="ink", width=1.4, dash="dotted")
            c.circle(h, 0.062, fill="white", color="white", width=0.1)
            c.text(h, r"\strut H", pos="center", size="footnotesize")
        for at, b in pair:
            for k in at:
                if k == "C1'":
                    c.circle(q(at[k]), 0.045, fill=GREY, color="ink", width=0.6)
                elif k[0] in "NO" and k not in ("N9",) and not (k == "N1" and b in "CT"):
                    c.circle(q(at[k]), 0.085, fill="white", color="white", width=0.1)
                    c.text(q(at[k]), r"\strut " + k[0], pos="center")
        l, r = q(pair[0][0]["C1'"]), q(pair[1][0]["C1'"])
        assert abs(np.linalg.norm(l - r) / S - 1.044) < 0.002
        for e in (l, r):
            c.path([e - (0, 0.08), e - (0, 0.42)], color="muted", width=0.6)
        c.arrow(l - (0, 0.36), r - (0, 0.36), color="ink", width=0.8, both=True)
        c.text(((l + r) / 2)[0:2] - (0, 0.52), r"$1.04$ nm", pos="center")
    # three trials between two posts at the same distance
    gap, y = 1.04 * 0.95, 0.62
    for x, one, two, words in ((0.42, "A", "T", "fits"), (2.17, "A", "G", "too wide"), (3.92, "C", "T", "too narrow")):
        long, short = 0.56 * gap, 0.44 * gap
        for px in (x - 0.04, x + gap + 0.04):
            c.path([(px, y - 0.22), (px, y + 0.22)], color=GREY, width=5.0)
        a, b = (long if one in "AG" else short) - 0.01, (long if two in "AG" else short) - 0.01
        d = 0.10 if a + b > gap else 0.0
        block(c, x, y + d, one, a, 0.17)
        block(c, x + gap, y - d, two, b, 0.17, -1)
        say(c, x + gap / 2, 0.16, words)
