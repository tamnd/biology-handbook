"""P1, Chapter 13, fig:p1-13-light-strip (mech:p1-13-light-to-bend, section 4). A model shoot cut lengthwise at four steps: light, exits, walls, bend."""

import numpy as np

from _p1_13 import Tissue, bent, dots, light, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.75
VW, VH = 1.30, 2.26
D = 0.52
X = 0.72


def shoot(c, deg=0.0, x=X, arc=1.0, low=0.30):
    c.view(0, VW, 0, VH)
    t = Tissue(bent(x, 0.06, low, arc, deg, 0.52, n=160), D, tip=0.9)
    t.draw(c, 4, 7, s1=0.88)
    return t


@figure("p1-13-light-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="A strip of four panels with the same shoot, cut lengthwise. Panel a: light arrows from the left, and the left cells carry more marks of light. Panel b: near the tip, "
            "arrows of auxin point from left to right, and dots gather on the right. Panel c: the dots run down the right side, and small H plus signs stand in the walls there. "
            "Panel d: the cells on the right are longer, and the shoot leans to the left.")
def strip(a, b, d, e):
    t = shoot(a)
    light(a, 0.02, 0.38, 1.98, 1.66, 1.34)
    for s in (0.94, 0.80, 0.68, 0.56):
        for u, r in ((-0.72, 0.050), (-0.25, 0.034)):
            q = t.at(s, u)
            a.polygon([q + [-r, -r], q + [r, -r], q + [0, r]], fill="ink", color=None)
    a.caption = "light"
    t = shoot(b)
    for s in (0.80, 0.69):
        b.arrow(tuple(t.at(s, -0.80)), tuple(t.at(s, 0.32)), color="accent", width=1.5)
    dots(b, [t.at(s, u) for s, u in ((0.93, 0.45), (0.85, 0.62), (0.85, 0.85), (0.77, 0.62), (0.75, 0.86), (0.69, 0.62), (0.66, 0.86), (0.93, -0.40))])
    b.caption = "auxin crosses"
    t = shoot(d, x=0.56)
    dots(d, [t.at(s, u) for s in (0.80, 0.68, 0.56, 0.44, 0.32, 0.20) for u in (0.64, 0.87)] + [t.at(0.56, -0.75), t.at(0.32, -0.75)])
    for y in (0.62, 1.04, 1.46):
        d.segment((0.56 + D / 2, y), (0.56 + D / 2 + 0.09, y), color="ink", width=0.6)
        say(d, 0.56 + D / 2 + 0.08, y, "H$^+$", pos="right")
    d.caption = "acid walls"
    t = shoot(e, deg=36, x=0.98)
    dots(e, [t.at(s, u) for s in (0.68, 0.56, 0.44, 0.32) for u in (0.64, 0.87)])
    e.caption = "the bend"
    _ = np
