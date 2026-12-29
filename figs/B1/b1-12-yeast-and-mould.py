"""B1, Chapter 12, fig:b1-12-yeast-and-mould (section 2). A yeast and a mould at one scale: a micrometre is 0.050 inch."""

import math

import numpy as np

from _b1_12 import CODE, YEAST, bar, lead, oval, rod, say, w, web, yeast  # noqa: F401
from bhb.figlib import MAIN, figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
UM = 0.050
WA, WB, HP = 1.96, 3.16, 3.10


def spores(c, base, direction, n):
    d = np.array([math.cos(math.radians(direction)), math.sin(math.radians(direction))])
    for k in range(n):
        c.polygon(oval(*(base + d * (3.2 * UM * (k + 0.5))), 1.65 * UM), fill=tint("plastid", 0.55), color="ink", width=0.7)


def bottle(c, base, direction, long, wide, neck=True):
    """A cell of the brush, with its foot at base. Returns its tip."""
    half = [(0, 0.28), (0.25, 0.5), (0.6, 0.45), (0.85, 0.16), (1.0, 0.14)] if neck else [(0, 0.38), (0.4, 0.45), (0.9, 0.5), (1.0, 0.36)]
    p = np.array(half) * (long, wide)
    pts = np.vstack([p, (p * [1, -1])[::-1]])
    c.polygon(sh.place(pts, base, direction), fill=YEAST, color="ink", width=0.8)
    return np.asarray(base) + long * np.array([math.cos(math.radians(direction)), math.sin(math.radians(direction))])


@figure("b1-12-yeast-and-mould", size=(W, H), aspect="equal", panels=2, cols=2, ratios=(WA, WB),
        alt="Panel a: five round yeast cells about 5 micrometres wide. Each shows a nucleus, one carries a small bud and one shows a round scar. A small rod beside "
            "them is Escherichia coli. Panel b: branched threads of a mould about 4 micrometres wide with cross walls, below a line that marks the surface of the "
            "food. One thread rises above the line and ends in a brush with rows of round spores. Dots around the tips below the line are enzymes.")
def two(a, b):
    a.view(0, WA, 0, HP)
    d = 5 * UM
    yeast(a, 0.52, 2.32, d * 1.12, 1, bud=0.55, angle=35, width=0.9)
    yeast(a, 1.22, 2.42, d, 2, width=0.9)
    yeast(a, 1.42, 1.78, d * 1.08, 3, scar=-20, width=0.9)
    yeast(a, 0.78, 1.68, d * 0.95, 4, width=0.9)
    yeast(a, 0.42, 1.22, d * 1.02, 5, width=0.9)
    rod(a, 1.10, 1.14, 2.4 * UM, 0.9 * UM, 25, width=0.6)
    say(a, 0.40, 2.86, "bud")
    lead(a, (0.46, 2.76), (0.68, 2.50))
    say(a, 1.62, 1.36, "scar")
    lead(a, (1.62, 1.47), (1.57, 1.68))
    say(a, 1.12, 0.84, r"\textit{E. coli}")
    lead(a, (1.12, 0.95), (1.10, 1.08))
    bar(a, 0.62, 0.34, 10 * UM, "10 µm")
    a.caption = "yeast"

    b.view(0, WB, 0, HP)
    top = 1.18
    f = 4 * UM
    b.polygon([(0.0, 0.0), (WB, 0.0), (WB, top), (0.0, top)], fill=tint("membrane", 0.86), color=None)
    b.path([(0.0, top), (WB, top)], color="ink", width=1.0)
    tips = []
    # enzymes first, below the threads
    ends = {"left": (0.34, 0.62), "low": (0.92, 0.26), "right": (2.52, 0.34), "far": (2.80, 0.80)}
    rs = sh.rng("enzymes")
    for x, y in ends.values():
        for _ in range(42):
            t, r = rs.uniform(0, 2 * math.pi), 0.10 + 0.20 * abs(rs.normal(0, 0.55))
            if y + r * math.sin(t) < top - 0.04 and 0.03 < y + r * math.sin(t) and x + r * math.cos(t) < WB - 0.04:
                tips.append((x + r * math.cos(t), y + r * math.sin(t)))
    b.stipple(tips, 0.026, color="accent", layer=MAIN)
    p = np.array([1.50, 1.66])
    b.polygon([(1.50 - f / 2, 0.95), (1.50 + f / 2, 0.95), (1.50 + f / 2, p[1]), (1.50 - f / 2, p[1])], fill=YEAST, color="ink", width=0.9)
    web(b, [[(1.50, 0.72), (1.10, 0.86), (0.70, 0.82), ends["left"]], [(1.16, 0.84), (1.06, 0.58), ends["low"]], [(1.50, 0.72), (1.86, 0.56), (2.20, 0.52), ends["right"]],
            [(2.00, 0.53), (2.30, 0.74), ends["far"]], [(1.50, 0.72), (1.50, 0.85), (1.50, 1.07)]], f, ((0, 0.24), (0, 0.70), (1, 0.55), (2, 0.28), (2, 0.72), (3, 0.55)), width=0.9)
    b.polygon([(1.50 - f / 2 + 0.006, 1.00), (1.50 + f / 2 - 0.006, 1.00), (1.50 + f / 2 - 0.006, 1.10), (1.50 - f / 2 + 0.006, 1.10)], fill=YEAST, color=None)
    b.path([(1.50 - f / 2, 1.00), (1.50 + f / 2, 1.00)], color="ink", width=0.8)
    # the cut in the stalk
    b.polygon([(1.36, 1.36), (1.64, 1.42), (1.64, 1.47), (1.36, 1.41)], fill="white", color=None)
    b.path([(1.36, 1.36), (1.64, 1.42)], color="ink", width=0.8)
    b.path([(1.36, 1.41), (1.64, 1.47)], color="ink", width=0.8)
    for m, t0 in ((-0.055, 116), (0.0, 90), (0.055, 64)):
        foot = p + (m, -0.01)
        tip = bottle(b, foot, t0, 8.0 * UM, 3.4 * UM, neck=False)
        for k in (-1, 0, 1):
            t = t0 + 13 * k
            across = np.array([-math.sin(math.radians(t0)), math.cos(math.radians(t0))]) * 0.045 * k
            q = bottle(b, tip + across, t, 6.0 * UM, 2.4 * UM)
            spores(b, q, t + 2 * k, 4 if (k + t0) % 2 else 3)
    say(b, 2.46, 2.62, "spores", pos="right")
    lead(b, (2.45, 2.62), (2.33, 2.65))
    say(b, 0.02, 1.32, "air", pos="right")
    say(b, 0.02, 1.02, "food", pos="right")
    say(b, 1.72, 0.14, "enzymes", pos="center")
    lead(b, (2.06, 0.15), (2.36, 0.24))
    say(b, 3.12, 1.32, "surface", pos="left")
    b.caption = "mould"
