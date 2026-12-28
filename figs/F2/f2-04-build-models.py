"""F2, Chapter 4, fig:build-models. A home model of a molecule: soft sweets for the atoms and cocktail sticks for the
bonds. Four sticks in one sweet push apart to a tetrahedron; take two away and bend the rest, and you have water."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure

HALF = math.radians(104.5) / 2


@figure("f2-04-build-models", size=(w(0.8), 2.4),
        alt="On the left, a model of methane made from sweets and sticks: one central sweet with four sticks to four"
            " outer sweets, spread to a tetrahedron. On the right, a model of water: one central sweet with two"
            " sticks to two sweets in a wide V, and two bare sticks standing for the two lone pairs.")
def build_models(c):
    # methane model
    cc = (-2.4, 0.0)
    for a in (55, 125, 235, 305):
        t = math.radians(a)
        end = (cc[0] + 1.1 * math.cos(t), cc[1] + 1.1 * math.sin(t))
        c.segment(cc, end, color="muted", width=1.6)
        c.circle(end, 0.22, fill="light", color="ink", width=0.9)
    c.circle(cc, 0.3, fill="wall", color="ink", width=1.0)
    c.text((-2.4, -1.25), "methane", pos="below")

    # water model
    o = (2.4, 0.2)
    for s in (-1, 1):
        end = (o[0] + s * 1.1 * math.sin(HALF), o[1] - 1.1 * math.cos(HALF))
        c.segment(o, end, color="muted", width=1.6)
        c.circle(end, 0.22, fill="light", color="ink", width=0.9)
    for a in (62, 118):
        t = math.radians(a)
        end = (o[0] + 0.8 * math.cos(t), o[1] + 0.8 * math.sin(t))
        c.segment(o, end, color="muted", width=1.6, dash="dashed")
    c.circle(o, 0.3, fill="energy", color="ink", width=1.0)
    c.text((2.4, -1.25), "water", pos="below")
