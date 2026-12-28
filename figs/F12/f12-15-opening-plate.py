"""F12, Chapter 15, fig:f12-15-opening-plate (index.md). Photographs on the wall beside the stairs, and a child who looks at them."""

import numpy as np

from _f12_15 import DARK, FAINT, GREY, PALE, RED, SHADE, SOFT, bust, closed, face, frame, limb, line, oval, put, w
from bhb.figlib import figure

W, H = w(1), 3.40
STEPS = 7


def stairs(c):
    """The stairs go up from the left to the right in front of the wall."""
    x0, y0, dx, dy = 0.03, 0.14, (W - 0.06) / STEPS, 0.115
    pts = [(x0, 0.03)]
    for i in range(STEPS):
        pts += [(x0 + dx * i, y0 + dy * i), (min(x0 + dx * (i + 1), W - 0.03), y0 + dy * i)]
    pts += [(W - 0.03, 0.03)]
    c.polygon(pts, fill=PALE, color=None)
    c.path(pts[1:-1], color="ink", width=1.2)


def child(c):
    """A child on the stairs, seen from the side, with the head lifted to the pictures on the right."""
    x, y = 0.62, 0.14
    for u in (-0.07, 0.06):
        limb(c, [(x + u, y + 0.42), (x + u, y + 0.22), (x + u + 0.01, y + 0.06)], 0.105, fill=SOFT)
        c.polygon(closed((x + u - 0.06, y), (x + u - 0.06, y + 0.07), (x + u + 0.04, y + 0.07), (x + u + 0.14, y + 0.03), (x + u + 0.14, y)), fill=DARK, color="ink", width=0.7)
    c.polygon(closed((x - 0.17, y + 0.36), (x - 0.15, y + 0.62), (x - 0.11, y + 0.84), (x + 0.0, y + 0.925), (x + 0.13, y + 0.87), (x + 0.15, y + 0.60), (x + 0.17, y + 0.36), n=6), fill=RED, color="ink",
              width=1.0)
    q = put(x + 0.04, y + 1.10, 0.50, 16, True)
    face(c, q)
    c.polygon(q(closed((-0.40, 0.22), (-0.28, 0.45), (-0.04, 0.55), (0.22, 0.51), (0.42, 0.33), (0.47, 0.08), (0.42, -0.16), (0.26, -0.20), (0.18, -0.02), (0.02, 0.10), (-0.10, 0.24), (-0.28, 0.26),
                       n=6)), fill=DARK, color="ink", width=0.8)
    for i in range(4):
        c.polygon(q(oval(0.44 + 0.02 * i, -0.24 - 0.14 * i, 0.075, 0.085, n=16)), fill=DARK, color="ink", width=0.6)
    limb(c, [(x + 0.02, y + 0.74), (x + 0.16, y + 0.62), (x + 0.36, y + 0.76)], 0.10, fill=RED)
    c.polygon(oval(x + 0.41, y + 0.80, 0.055, 0.055, n=20), fill="white", color="ink", width=0.8)


def seal(c, x0, y0, x1, y1, e=0.05):
    """The inner edge once more, over the shoulders."""
    c.path([(x0 + e, y0 + e), (x1 - e, y0 + e), (x1 - e, y1 - e), (x0 + e, y1 - e), (x0 + e, y0 + e)], color="ink", width=0.9)


def picture(c, box, people, inner="white", fill=SOFT):
    frame(c, *box, fill=fill, inner=inner)
    for args, kw in people:
        bust(c, *args, box=(box[0] + 0.05, box[1] + 0.05, box[2] - 0.05, box[3] - 0.05), **kw)
    seal(c, *box)


@figure("f12-15-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a wall beside a staircase with six framed photographs. A child on the stairs looks up at them. A young woman in an old picture and a girl in a new one have the "
            "same thick brows and the same plaits. An old man and a younger man laugh with the same open mouth. There are also a wedding, a baby, a boy with curls and a group of four.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=FAINT, color=None)
    stairs(c)
    # the grandmother at twenty, in an old frame, and the girl of today
    picture(c, (0.22, 1.98, 1.14, 3.16), [((0.68, 2.65, 0.63), dict(hair="plaits", hue=DARK, shirt=GREY, brow=3.0))], inner=PALE)
    picture(c, (1.36, 1.66, 2.22, 2.78), [((1.79, 2.30, 0.60), dict(hair="plaits", hue=DARK, shirt=RED, brow=3.0))])
    # two laughing men: the grandfather and the uncle, who joined the family at two
    picture(c, (2.44, 2.02, 3.86, 3.12), [((2.82, 2.66, 0.60), dict(hair="bald", hue=PALE, shirt=SOFT, mouth=1, lines=True, brow=1.0)),
                                          ((3.48, 2.66, 0.60), dict(hair="curls", hue=DARK, shirt=SHADE, mouth=1, brow=1.4))])
    # a wedding
    picture(c, (4.10, 2.12, 5.10, 3.14), [((4.39, 2.70, 0.46), dict(hair="long", hue=SOFT, shirt="white", brow=1.1)),
                                          ((4.83, 2.70, 0.46), dict(hair="short", hue=DARK, shirt=DARK, brow=1.2, beard=True))])
    # a baby and the step brother
    picture(c, (2.52, 1.12, 3.20, 1.80), [((2.86, 1.50, 0.44), dict(hair="baby", shirt=SHADE))], fill=RED)
    # the group: grandmother now, mother, step father, step brother
    picture(c, (3.42, 1.10, 5.06, 1.90), [((3.72, 1.55, 0.40), dict(hair="bun", hue=PALE, shirt=GREY, brow=2.4, lines=True, glasses=True)),
                                          ((4.10, 1.55, 0.40), dict(hair="long", hue=DARK, shirt=RED, brow=2.2)),
                                          ((4.46, 1.55, 0.40), dict(hair="short", hue=SOFT, shirt="white", brow=1.2)),
                                          ((4.80, 1.52, 0.36), dict(hair="curls", hue=SOFT, shirt=SHADE, brow=1.0))])
    child(c)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=None, color="ink", width=1.2)
