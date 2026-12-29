"""E4, Chapter 1, fig:e4-01-graptolite-match (02-graptolites-tell-the-layer.md). Three made-up walls and four graptolites.
The shapes are our own simple drawings of the kinds in the zones of Dob's Linn: Normalograptus or Akidograptus (two rows),
a thin one with two rows, Monograptus (one row of hooked cups), and Spirograptus (a spiral)."""

import numpy as np

from _e4_01 import CODE, GREY, KINDS, SHALE, curve, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
WIDE = 0.8
BASE = 0.14
# from bottom to top: g = grey bed, 1 to 4 = black bed with that graptolite, gap = a worn surface
WALLS = {
    "A": (0.42, [("g", 0.16), (1, 0.27), ("g", 0.24), (2, 0.29), ("g", 0.28), (3, 0.27), ("g", 0.2), (4, 0.27), ("g", 0.16)]),
    "B": (1.86, [("g", 0.12), (1, 0.27), ("g", 0.16), (2, 0.27), ("g", 0.12), ("gap", 0), (4, 0.29), ("g", 0.26)]),
    "C": (3.3, [("g", 0.16), (1, 0.38), ("g", 0.36), (2, 0.42), ("g", 0.3), (3, 0.38), ("g", 0.3), (4, 0.4), ("g", 0.2)]),
}


@figure("e4-01-graptolite-match", size=(W, H), aspect="equal",
        alt="Three columns of rock with grey and black beds, and four graptolites on the right. Lines join the beds with the same graptolite; the curved kind is missing in column B.")
def match(c):
    c.view(0, W, 0, H)
    where = {}
    for name, (x, beds) in WALLS.items():
        y, grey = BASE, 0
        gap = None
        for what, high in beds:
            if what == "gap":
                gap = y
                where[name, 3] = y
                continue
            c.polygon(rect(x, y, x + WIDE, y + high), fill=SHALE if what != "g" else GREY[1 + 2 * (grey % 2)], color="ink", width=0.6)
            if what == "g":
                grey += 1
            else:
                where[name, what] = y + high / 2
                size = {1: 0.22, 2: 0.22, 3: 0.24, 4: 0.24}[what]
                for d in (-0.24, 0.0, 0.24):
                    KINDS[what - 1](c, x + WIDE / 2 + d, y + high / 2, size, fill="white", edge=None, width=0)
            y += high
        if gap:
            xs = np.linspace(x - 0.05, x + WIDE + 0.05, 9)
            ys = gap + np.array([0, 0.025, 0.0, -0.025, 0.0, 0.025, 0.0, -0.025, 0.0])
            c.path(curve(np.stack([xs, ys], axis=1), n=6), color="accent", width=2.0)
        say(c, x + WIDE / 2, y + 0.14, name)
    xa, xb, xc = (WALLS[n][0] for n in "ABC")
    xg = 4.78
    for k in (1, 2, 3, 4):
        col, dash, wd = ("accent", "dashed", 1.0) if k == 3 else ("ink", "solid", 0.8)
        m = 0.04
        c.path([(xa + WIDE + m, where["A", k]), (xb - m - 0.03 * (k == 3), where["B", k])], color=col, width=wd, dash=dash)
        c.path([(xb + WIDE + m + 0.03 * (k == 3), where["B", k]), (xc - m, where["C", k])], color=col, width=wd, dash=dash)
        c.path([(xc + WIDE + m, where["C", k]), (xg - 0.32, where["C", k])], color="ink", width=0.8)
        KINDS[k - 1](c, xg + (0.02 if k > 2 else -0.05), where["C", k], {1: 0.56, 2: 0.6, 3: 0.62, 4: 0.72}[k])
