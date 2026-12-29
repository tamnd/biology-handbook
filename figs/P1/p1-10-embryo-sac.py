"""P1, Chapter 10, fig:p1-10-embryo-sac (05-a-tube-through-the-style.md). An ovule cut lengthwise, before fertilisation."""

import numpy as np

from _p1_10 import DUST, ONE, ONE_PALE, TWO, TWO_PALE, curve, lead, loop, nucleus, oval, say, sperm, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
X = 2.62


def shell(a, b, low, high, gap, n=90):
    """A cup around the sac, open at the lower end: the outline from one lip of the opening to the other."""
    t0 = np.arcsin(gap / a)
    t = np.linspace(-np.pi / 2 + t0, 1.5 * np.pi - t0, n)
    y = np.sin(t)
    return np.stack([X + a * np.cos(t), (low + high) / 2 + (high - low) / 2 * y], axis=1)


@figure("p1-10-embryo-sac", size=(W, H), aspect="equal",
        alt="An ovule cut lengthwise, with two coats that leave a narrow opening at the lower end. Inside lies a clear oval bag, the embryo sac. At the opening sit three cells: "
            "the egg cell, and two synergids beside it. In the middle is the large central cell with two nuclei. At the upper end are three small cells. Each nucleus carries the "
            "letter n. The coats carry 2n. A pollen tube with two sperm cells comes up to the opening from below.")
def embryo_sac(c):
    c.view(0, W, 0, H)
    # the stalk and the two coats
    c.polygon(np.vstack([curve([(X - 0.24, 3.20), (X - 0.22, 3.42), (X - 0.30, H)], 12), curve([(X + 0.18, H), (X + 0.24, 3.40), (X + 0.24, 3.20)], 12)]), fill=TWO, color="ink", width=1.0)
    c.polygon(np.vstack([shell(1.12, 1.5, 0.62, 3.34, 0.07), shell(0.94, 1.3, 0.80, 3.20, 0.07)[::-1]]), fill=TWO, color="ink", width=1.0)
    c.polygon(np.vstack([shell(0.92, 1.3, 0.82, 3.18, 0.07), shell(0.76, 1.2, 0.96, 3.06, 0.07)[::-1]]), fill=tint("series4", 0.62), color="ink", width=1.0)
    c.polygon(oval(X, 2.01, 0.76, 1.05, n=90), fill=TWO_PALE, color="ink", width=0.8)
    # the sac
    sac = loop([(X, 1.06), (X + 0.34, 1.16), (X + 0.56, 1.52), (X + 0.60, 2.02), (X + 0.50, 2.56), (X + 0.24, 2.86), (X, 2.92), (X - 0.24, 2.86), (X - 0.50, 2.56), (X - 0.60, 2.02), (X - 0.56, 1.52), (X - 0.34, 1.16)])
    c.polygon(sac, fill=ONE_PALE, color="ink", width=1.3)
    # the egg cell between and above the two helpers
    c.polygon(loop([(X, 1.24), (X + 0.13, 1.42), (X + 0.18, 1.66), (X, 1.82), (X - 0.18, 1.66), (X - 0.13, 1.42)]), fill=tint("series3", 0.25), color="ink", width=1.1)
    for m in (1, -1):
        c.polygon(loop([(X + 0.02 * m, 1.09), (X + 0.24 * m, 1.14), (X + 0.44 * m, 1.36), (X + 0.40 * m, 1.62), (X + 0.24 * m, 1.62), (X + 0.13 * m, 1.36)]), fill=ONE, color="ink", width=1.0)
        nucleus(c, X + 0.29 * m, 1.40)
        for k in range(4):
            c.path([(X + (0.04 + 0.035 * k) * m, 1.10 + 0.006 * k), (X + (0.05 + 0.035 * k) * m, 1.19 + 0.01 * k)], color="ink", width=0.6)
    nucleus(c, X, 1.64)
    # the central cell with two nuclei, and the three cells at the far end
    nucleus(c, X - 0.095, 2.14, r=0.095)
    nucleus(c, X + 0.095, 2.14, r=0.095)
    for u, v in ((-0.27, 2.62), (0.0, 2.72), (0.27, 2.62)):
        c.polygon(oval(X + u, v, 0.135, 0.135), fill=ONE, color="ink", width=1.0)
        nucleus(c, X + u, v, r=0.08)
    c.label((X - 1.03, 2.02), "2n", pos="center")
    # the tube
    p = tip_of([(X - 0.95, 0.10), (X - 0.50, 0.16), (X - 0.12, 0.30), (X, 0.58)], 0.12, "white", c, width=0.9)
    sperm(c, *p[96], 60, 0.85)
    sperm(c, *p[78], 38, 0.85)
    # words
    r = X + 1.36
    say(c, r, 2.86, "three small cells", pos="right")
    lead(c, (r - 0.02, 2.86), (X + 0.41, 2.66))
    say(c, r, 2.22, "central cell", pos="right")
    lead(c, (r - 0.02, 2.22), (X + 0.40, 2.10))
    say(c, r, 1.68, "egg cell", pos="right")
    lead(c, (r - 0.02, 1.68), (X + 0.17, 1.66))
    say(c, r, 1.18, "helper", pos="right")
    lead(c, (r - 0.02, 1.18), (X + 0.38, 1.34))
    say(c, r - 0.30, 0.44, "opening", pos="right")
    lead(c, (r - 0.32, 0.46), (X + 0.03, 0.72))
    say(c, X - 1.42, 1.28, "two coats", pos="left")
    lead(c, (X - 1.40, 1.28), (X - 1.02, 1.42))
    lead(c, (X - 1.40, 1.28), (X - 0.80, 1.50))
    say(c, X - 1.42, 0.62, "sperm cells", pos="left")
    lead(c, (X - 1.40, 0.58), (X - 0.30, 0.25))
    say(c, X - 1.02, 0.12, "pollen tube", pos="left")
