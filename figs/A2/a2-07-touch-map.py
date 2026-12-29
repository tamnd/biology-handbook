"""A2, Chapter 7, fig:a2-07-touch-map (05-a-map-of-touch-on-the-skin.md). (a) The outline of the body from the shared outlines of the volume (BodyParts3D) and the two-point thresholds of Koo and co-workers 2016 as pairs of points at their true distance in print, rounded means of women and men. (b) Middles of the fields of touch fibres: 241 and 12 for each square centimetre after Corniani and Saal 2020, at places drawn by chance with a smallest distance between them."""

import numpy as np

from _a2_07 import SKIN, lead, say, w
from _a2_body import Body
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
MM = 1 / 25.4
PLACES = [("upper arm", 20, (196, 1330), 2.86), ("forearm", 16, (243, 1000), 2.26), ("back of the hand", 12, (250, 868), 1.66), ("palm", 8, (268, 826), 1.06), ("finger", 4, (290, 748), 0.46)]
SIDE = 1.36


def sheet(rng, n):
    """n places in the unit square, far from each other: each new one is the best of many tries."""
    p = [rng.random(2)]
    while len(p) < n:
        q = 0.02 + 0.96 * rng.random((60, 2))
        d = np.min(np.hypot(*(q[:, None] - np.array(p)[None]).transpose(2, 0, 1)), axis=1)
        p.append(q[np.argmax(np.minimum(d, 1.2 * np.minimum(q, 1 - q).min(1) + 0.4 * d))])
    return np.array(p)


@figure("a2-07-touch-map", size=(W, H), aspect="equal",
        alt="Two parts. (a) An outline of a body with five marked places on one arm. Beside it stand two black points for each place at the true distance: finger 4 "
            "millimetres, palm 8, back of the hand 12, forearm 16 and upper arm 20. (b) Two squares of skin, each one centimetre wide and much enlarged. The one "
            "from a fingertip holds 241 small dots, the one from an arm holds 12. On each lie two larger black points 4 millimetres apart. On the fingertip many dots lie "
            "between them, and on the arm there is hardly one.")
def touch_map(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    b = Body(c, view="front", at=(0.70, 0.06), s=1 / 520)
    b.draw("surface/skin", fill=SKIN, width=1.1)
    for name, d, at, y in PLACES:
        q = b.p(*at)
        x = 1.60
        lead(c, (x - 0.02, y), q)
        c.circle(q, 0.034, fill="white" if name.startswith("back") else "accent", color="accent")
        say(c, x, y, name, pos="right")
        for u in (0, d * MM):
            c.circle((2.82 + u, y), 0.036, fill="ink", color="ink")
    x0 = W - SIDE - 0.02
    say(c, x0 - 0.22, H - 0.12, "(b)", pos="right")
    for name, n, y0 in (("fingertip", 241, 1.96), ("arm", 12, 0.28)):
        c.polygon([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE), (x0, y0 + SIDE)], fill=SKIN, color="ink", width=0.9)
        for q in sheet(sh.rng("a2-07", name), n):
            c.circle((x0 + SIDE * q[0], y0 + SIDE * q[1]), 0.014, fill="accent", color="accent")
        for u in (-0.2, 0.2):
            c.circle((x0 + SIDE * (0.5 + u), y0 + SIDE / 2), 0.050, fill="ink", color="ink")
        say(c, x0 + SIDE / 2, y0 - 0.14, name)
