"""P1, Chapter 11, fig:p1-11-coconut-cut (section 7). A coconut cut lengthwise before and after it germinates. A drawing, after Harries (2012) and Edmondson (1941)."""

import numpy as np

from _p1_11 import HUSK, LEAF, SHELL, SOFT, STEM, STORE, WATER, YOUNG, blade, lead, line, nut_line, put, rod, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
VW, VH = 2.60, 2.62


def fruit(c, x, y, s, grown=False):
    q = put(x, y, s)
    c.polygon(q(nut_line()), fill=HUSK, color="ink", width=1.6)
    for v in (-0.27, -0.24, 0.24, 0.27):
        c.spline(q([(-0.36, v * 0.55), (-0.05, v * 1.06), (0.28, v * 0.86)]), color="ink", width=0.35)
    for v in (-0.10, 0.0, 0.10):
        c.path(q([(-0.45, v), (-0.33, v * 0.9)]), color="ink", width=0.35)
    o = np.array([-0.02, 0.0])
    e = lambda a, b: sh.blob(a, b, rough=0, n=64) + o
    c.polygon(q(e(0.290, 0.225)), fill=SHELL, color="ink", width=0.8)
    c.polygon(q(e(0.268, 0.203)), fill="white", color=None)
    c.polygon(q(e(0.225, 0.160)), fill="white" if grown else "white", color="ink", width=0.6)
    return q, e


@figure("p1-11-coconut-cut", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: a coconut fruit cut lengthwise. From outside to inside: a thin skin, a thick husk of fibres, a hard dark shell, white meat and a hollow space partly filled with water. "
            "At the right end a small embryo lies in the meat under a soft spot of the shell. Panel b: the same fruit later. A spongy ball fills much of the hollow space, a shoot with two pointed leaves leaves the "
            "husk at the right end and bends up, and roots grow through the husk and down.")
def cut(a, b):
    for c in (a, b):
        c.view(0, VW, 0, VH)
    x, y, s = 1.28, 1.30, 2.20
    q, e = fruit(a, x, y, s)
    p = e(0.225, 0.160)
    lv = p[p[:, 1] < 0.03]
    lv = lv[np.argsort(lv[:, 0])]
    a.polygon(q(lv), fill=WATER, color="ink", width=0.6)
    a.polygon(q([(0.24, -0.018), (0.262, -0.018), (0.262, 0.018), (0.24, 0.018)]), fill="white", color=None)
    a.polygon(q(sh.blob(0.028, 0.022, rough=0, n=20) + [0.232, 0.0]), fill=YOUNG, color="ink", width=0.7)
    say(a, 0.40, 2.46, "husk")
    lead(a, (0.44, 2.36), q([(-0.30, 0.215)])[0])
    say(a, 1.12, 2.46, "shell")
    lead(a, (1.12, 2.36), q([(-0.07, 0.215)])[0])
    say(a, 1.86, 2.46, "meat")
    lead(a, (1.82, 2.36), q([(0.10, 0.160)])[0])
    say(a, 0.66, 0.14, "water")
    lead(a, (0.72, 0.25), q([(-0.12, -0.08)])[0])
    say(a, 2.00, 0.14, "embryo")
    lead(a, (1.98, 0.25), q([(0.235, -0.012)])[0])
    a.caption = "before"
    x, s = 1.02, 1.90
    y = 1.12
    q, e = fruit(b, x, y, s, grown=True)
    b.polygon(q(sh.spline([(-0.17, 0.0), (-0.12, 0.10), (0.02, 0.13), (0.14, 0.09), (0.215, 0.02), (0.215, -0.02), (0.14, -0.09), (0.02, -0.13), (-0.12, -0.10)], 8, closed=True)), fill=SOFT, color="ink", width=0.8)
    for u, v in ((-0.10, 0.03), (-0.05, -0.05), (0.0, 0.05), (0.05, -0.03), (0.10, 0.03), (0.0, -0.09), (-0.03, 0.0), (0.12, -0.03)):
        b.circle(tuple(q([(u, v)])[0]), 0.018, fill="white", color="ink", width=0.4)
    t = q([(0.20, 0.0), (0.34, 0.0)])
    for v, z in ((-0.20, 0.30), (0.02, 0.22), (0.22, 0.34)):
        line(b, tuple(q([(0.36, -0.01)])[0]), (x + 0.80 + v * 0.3, 0.80), (x + 0.82 + v, z), width=2.0)
    rod(b, [t[0], t[1], (x + 0.92, y + 0.12), (x + 1.02, y + 0.50)], 0.10, fill=STEM)
    blade(b, (x + 1.01, y + 0.46), 104, 0.92, 0.20, veins=0, fill=LEAF)
    blade(b, (x + 1.03, y + 0.46), 68, 0.76, 0.18, veins=0, fill=LEAF)
    say(b, 0.62, 2.30, "sponge")
    lead(b, (0.68, 2.19), q([(-0.06, 0.08)])[0])
    say(b, 0.46, 0.14, "roots")
    lead(b, (0.72, 0.16), (1.66, 0.40))
    b.caption = "after it germinates"
