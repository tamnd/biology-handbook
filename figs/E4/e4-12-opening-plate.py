"""E4, Chapter 12, fig:e4-12-opening-plate (index.md). Half a metre of the wall at Meishan, to scale. The heights of the beds
follow yin2001 and burgess2014: Bed 25 is 4 cm of pale ash clay, Bed 26 is 6 cm of dark clay, Bed 27 is 16 cm of
limestone with the boundary in its middle, and Bed 28 is 4 cm of ash clay."""

import numpy as np

from _e4_12 import ASH, DARK, LIMESTONE, bar, box, brachiopod, claraia, hand, layers, say, snail, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.5
CM = 3.36 / 45                                     # inches for one centimetre of rock
X0, X1 = 0.05, 3.78


def y(cm):
    return 0.07 + (cm + 27) * CM


@figure("e4-12-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a wall of rock layers, about 45 centimetres high, with a scale bar of 10 centimetres and a hand. "
            "From below: grey limestone with shells, a pale band, a dark band, grey limestone, a second pale band, and thin "
            "layers of mudstone with a few flat shells.")
def plate(c):
    c.view(0, W, 0, H)
    rs = np.random.RandomState(4)
    for a, b, fill in ((-27, -18, LIMESTONE), (-18, -14, ASH), (-14, -8, DARK), (-8, 8, LIMESTONE), (8, 12, ASH), (12, 18, tint("muted", 0.6))):
        box(c, X0, y(a), X1, y(b), fill)
    layers(c, X0 + 0.68, X1, y(-14), y(-8), 9, color=tint("ink", 0.4), width=0.4)
    layers(c, X0, X1, y(12), y(18), 7, color=tint("ink", 0.45), width=0.4)
    for a, b in ((-18, -14), (8, 12)):
        pts = np.stack([rs.uniform(X0 + 0.03, X1 - 0.03, 150), rs.uniform(y(a) + 0.03, y(b) - 0.03, 150)], axis=1)
        c.stipple(pts, 0.008, color=tint("membrane", 0.45), layer=MAIN)
    for a in (-18, -14, -8, 8, 12):                # the borders of the beds are a little rough
        x = np.linspace(X0, X1, 40)
        c.path(np.stack([x, y(a) + 0.012 * sh.wobble(40, sh.rng("bed", a))], axis=1), color="ink", width=0.7)
    for k, (u, v, t) in enumerate(((1.0, -21, 10), (1.32, -24.4, -25), (1.62, -20.6, 160), (1.95, -23.6, 15), (2.3, -20.8, -12), (0.98, -25.2, 190), (2.58, -24.6, 30),
                                   (2.95, -21.2, 5), (3.3, -24.2, -20), (3.55, -20.6, 14), (1.68, -25.4, 8), (2.26, -25.4, 170))):
        if k % 4 == 3:
            snail(c, u, y(v), 0.24, foot=False)
        else:
            brachiopod(c, u, y(v), 0.21 + 0.03 * (k % 3), turn=t, fill=tint("muted", 0.9))
    for u, v, t in ((0.9, 14.2, 4), (1.75, 16.3, -6), (2.3, 13.8, 175)):
        claraia(c, u, y(v), 0.2, turn=t, fill=tint("muted", 0.88), rays=0.25)
    brachiopod(c, 2.45, y(-4.4), 0.17, turn=20, fill=tint("muted", 0.9))
    c.path([(X0, y(0)), (2.72, y(0))], color="accent", width=1.2, dash="dashed")
    say(c, 0.75, y(0) + 0.13, "start of the Triassic, 251.9", pos="right", color="accent")
    for v, t in ((-22.5, "Bed 24"), (-16, "Bed 25"), (-11, "Bed 26"), (-4.2, "Bed 27"), (10, "Bed 28")):
        say(c, X0 + 0.06, y(v), rf"\textbf{{{t}}}", pos="right")
    say(c, 0.75, y(-16), "ash, 251.941", pos="right")
    say(c, 0.75, y(10), "ash, 251.880", pos="right")
    box(c, X0, y(-27), X1, y(18), None, "ink", 1.0)
    hand(c, 3.28, y(-15.0), 18.5 * CM)
    c.brace((X1 + 0.08, y(11.6)), (X1 + 0.08, y(-17.6)), color="ink", math=False)
    say(c, X1 + 0.28, y(-3) + 0.24, ["the loss,", "about 60", "thousand years"], pos="right")
    say(c, X1 + 0.12, y(16.6), ["ages in millions", "of years"], pos="right", color="mutedtext")
    bar(c, X1 + 0.25, y(-24.2), 10 * CM, "10 cm")
