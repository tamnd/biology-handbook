"""E4, Chapter 7, fig:e4-07-opening-plate (index.md). The finds of 1 July 1984 on Maotianshan, on one slab: a half-round
film and a whole Naraoia of 4 to 5 cm. Our own drawing after the words of Hou and Bergström 1997 and the description of
Naraoia by Zhai and others 2019; the limbs are restored in light lines."""

import numpy as np

from _e4_07 import YELLOW, curve, head_shield, lead, naraoia, paint, say, scale_bar, sh, slab, w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
CM = 0.44                       # inches for one centimetre on the slab


def hammer(c):
    handle = sh.tube(curve([(4.30, 0.22), (4.52, 1.15), (4.72, 2.05)], 10), 0.17)
    c.polygon(handle, fill=tint("membrane", 0.30), color="ink", width=0.9)
    grip = sh.tube(curve([(4.30, 0.22), (4.40, 0.62), (4.47, 0.95)], 8), 0.21)
    c.polygon(grip, fill=tint("ink", 0.45), color="ink", width=0.9)
    top = np.array([(-0.42, -0.10), (-0.42, 0.13), (-0.20, 0.13), (-0.12, 0.085), (0.14, 0.09), (0.58, -0.03), (0.60, -0.07), (0.14, -0.075), (-0.12, -0.075), (-0.20, -0.10)])
    c.polygon(sh.place(top, (4.70, 2.13), -12, 0.92, False), fill=tint("ink", 0.62), color="ink", width=0.9)


@figure("e4-07-opening-plate", size=(W, H), aspect="equal",
        alt="A split slab of yellow mudstone with a geologist's hammer beside it. On it lie a half-round pale film with one straight and one curved side, and a whole animal seen from above, with a half-round head shield, a longer trunk shield, two feelers and a fringe of legs. A scale bar gives two centimetres.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=tint("plastid", 0.90), color=None)
    pts = np.array([(0.10, 0.42), (0.95, 0.24), (2.10, 0.30), (3.20, 0.20), (4.02, 0.44), (4.12, 1.30), (4.00, 2.25), (4.16, 2.92), (3.10, 3.10), (1.90, 3.02), (0.85, 3.14), (0.20, 2.86), (0.28, 1.90), (0.12, 1.15)])
    c.polygon(pts - (0, 0.09), fill=tint("membrane", 0.42), color="ink", width=0.8)
    c.polygon(pts, fill=YELLOW, color="ink", width=1.0)
    for a, b in (((0.35, 2.74), (1.5, 2.84)), ((3.45, 0.62), (3.95, 0.82)), ((0.32, 0.62), (1.05, 0.46))):
        c.segment(a, b, color=tint("membrane", 0.35), width=0.8)
    film = dict(body=tint("membrane", 0.94), part=tint("membrane", 0.94), far="white", hard="white", eye="ink", line="ink", edge="ink", soft=tint("ink", 0.35))
    s = 4.6 * CM
    c.polygon(sh.place(head_shield(), (0.72, 1.92), 24, s, False), fill=film["body"], color="ink", width=0.9)
    paint(c, naraoia(), 1.40, 1.16, s, 13, look=film, width=0.9)
    say(c, 0.42, 2.66, "first: a half-round film", pos="right")
    lead(c, (1.05, 2.56), (1.05, 2.34))
    say(c, 2.42, 2.66, "third: a whole animal", pos="right")
    lead(c, (3.1, 2.56), (2.98, 1.92))
    say(c, 2.62, 0.47, "head shield", pos="right")
    lead(c, (3.0, 0.57), (2.95, 1.16))
    say(c, 1.28, 0.47, "trunk shield", pos="right")
    lead(c, (1.72, 0.57), (1.82, 0.94))
    scale_bar(c, 0.36, 0.98, 2 * CM, "2 cm")
    hammer(c)
