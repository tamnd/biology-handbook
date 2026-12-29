"""M2, Chapter 8, fig:m2-08-three-turns, the milestone figure. The books of three turns: 15 + 3 = 18 = 15 + 3."""

import numpy as np
from _m2_08 import carbon, coin, inch, lines, square
from bhb.figlib import figure

R, D = 0.047, 0.118


def rows(c, x, y, n, long, hot=(), cols=1, gap=0.13, wide=0.5):
    """n chains of `long` carbons, in columns; `hot` are pairs (chain, carbon)."""
    per = -(-n // cols)
    for k in range(n):
        px = x + (k // per - (cols - 1) / 2) * wide - (long - 1) * D / 2
        py = y + ((per - 1) / 2 - k % per) * gap
        c.segment((px, py), (px + (long - 1) * D, py), width=0.8, layer=2)
        for j in range(long):
            carbon(c, (px + j * D, py), (k, j) in hot, R)


@figure(
    "m2-08-three-turns",
    size=(5.35, 3.6),
    alt=(
        "A cycle that turns clockwise, with five stations. At the top three ribulose 1,5-bisphosphates, 15 carbons. Three carbon"
        " dioxides join, 3 carbons, and on the right stand six 3-phosphoglycerates, 18 carbons. Six ATP and six NADPH go in on the way down to"
        " six glyceraldehyde 3-phosphates, 18 carbons. There one of the six leaves with 3 carbons, and five triose phosphates, 15"
        " carbons, stay. They become three ribulose 5-phosphates, 15 carbons, and three ATP bring them back to the top. Each"
        " carbon is a disc. Three of the 18 discs are full: one of them leaves, and two are still there among the 15."
    ))
def three_turns(c):
    inch(c)

    def station(x, y, w, h, name, draw):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.07, fill="white", width=1.0, layer=1)
        lines(c, (x, y + h / 2 + 0.12), name)
        draw(x, y)

    # top
    station(2.35, 2.95, 0.72, 0.48, r"3 $\times$ ribulose 1,5-bisphosphate", lambda x, y: rows(c, x, y, 3, 5))
    station(4.05, 1.95, 1.0, 0.48, r"6 $\times$ 3-phosphoglycerate",
            lambda x, y: rows(c, x, y, 6, 3, hot={(0, 0), (1, 0), (2, 0)}, cols=2))
    station(3.45, 0.32, 1.0, 0.48, r"6 $\times$ glyceraldehyde 3-phosphate",
            lambda x, y: rows(c, x, y, 6, 3, hot={(0, 0), (1, 0), (2, 0)}, cols=2))
    station(1.25, 0.32, 1.0, 0.48, r"5 $\times$ triose phosphate",
            lambda x, y: rows(c, x, y, 5, 3, hot={(0, 0), (1, 0)}, cols=2))
    station(0.65, 1.95, 0.72, 0.48, r"3 $\times$ ribulose 5-phosphate",
            lambda x, y: rows(c, x, y, 3, 5, hot={(0, 2), (1, 2)}))
    kw = dict(width=2.0)
    # top to right
    t = np.radians(np.linspace(0, 1, 2))
    c.spline([(2.8, 2.9), (3.35, 2.78), (3.78, 2.56), (3.93, 2.44)], arrow="->", **kw)
    for k in range(3):
        carbon(c, (3.72 + 0.16 * k, 3.0), True, 0.055)
    c.label((4.12, 3.0), r"3\,\mathrm{CO_{2}}", pos="right")
    c.path([(3.75, 2.92), (3.55, 2.74)], color="accent", width=1.4, arrow="->")
    # right down
    c.spline([(4.05, 1.67), (4.03, 1.3), (3.88, 1.0), (3.74, 0.82)], arrow="->", **kw)
    coin(c, (4.42, 1.35), 3, r=0.085, word=None)
    c.label((4.53, 1.35), r"6\,\mathrm{ATP}", pos="right")
    square(c, (4.32, 1.02), cut=True, r=0.075, word=None)
    c.label((4.43, 1.02), r"6\,\mathrm{NADPH}", pos="right")
    # one leaves
    c.path([(3.98, 0.32), (4.45, 0.32)], color="accent", width=2.0, arrow="->")
    rows(c, 4.68, 0.32, 1, 3, hot={(0, 0)})
    lines(c, (4.72, 0.08), "one leaves")
    # bottom
    c.path([(2.92, 0.32), (1.79, 0.32)], arrow="->", **kw)
    c.text((2.35, 0.2), "five stay")
    # left up
    c.spline([(0.98, 0.84), (0.75, 1.1), (0.66, 1.4), (0.65, 1.67)], arrow="->", **kw)
    lines(c, (1.28, 1.25), "15 carbons,|dealt out again")
    # back to the top
    c.spline([(0.8, 2.44), (0.98, 2.58), (1.35, 2.78), (1.92, 2.9)], arrow="->", **kw)
    coin(c, (0.72, 2.85), 3, r=0.085, word=None)
    c.label((0.61, 2.85), r"3\,\mathrm{ATP}", pos="left")
    # the sum in the middle
    c.label((2.35, 2.02), r"15 + 3 = 18", pos="center")
    c.label((2.35, 1.78), r"18 - 3 = 15", pos="center")
