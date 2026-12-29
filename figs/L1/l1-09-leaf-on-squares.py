"""L1, Chapter 9, fig:l1-09-leaf-on-squares (05-thorns-and-bitter-leaves.md). The leaf area by squares, counted by this program."""

import numpy as np

from _l1_09 import CODE, GREEN, LEAF, at, bitten, leaf_outline, rect, say, sh, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.9), 1.95
NX, NY, STEP = 14, 9, 0.158
LONG, UP, DOWN, TURN, PLACE = 11.92, 1.358, 1.393, 8.92, (1.333, 3.527)       # in squares and degrees
BITE, R = (5.2, 7.16), 1.88                                      # the bite at the upper edge
HOLES = ((3.5, 3.5, 0.72), (9.5, 4.0, 0.76))
MIDDLES = np.array([(i + 0.5, j + 0.5) for j in range(NY) for i in range(NX)])


def whole():
    q = leaf_outline(1.0)
    return at(q * np.where(q[:, 1:] > 0, [[1.0, UP]], [[1.0, DOWN]]), *PLACE, LONG, TURN)


def counts():
    out = whole()
    rest = bitten(out, BITE, R)
    in_leaf = sh.inside(out, MIDDLES)
    eaten = in_leaf & (~sh.inside(rest, MIDDLES) | np.any([np.hypot(*(MIDDLES - h[:2]).T) < h[2] for h in HOLES], axis=0))
    return out, rest, MIDDLES[in_leaf], MIDDLES[eaten]


@figure("l1-09-leaf-on-squares", size=(W, H), aspect="equal",
        alt="Two outlines of the same leaf on squared paper. Left, the whole outline with the missing edge drawn as a dashed line; dots mark the 60 squares whose middle lies inside. Right, the same"
            " leaf with a bite out of the edge and two holes; crosses mark the 12 squares whose middle lies in the eaten parts.")
def on_squares(c):
    c.view(0, W, 0, H)
    out, rest, inside, eaten = counts()
    assert (len(inside), len(eaten)) == (60, 12), (len(inside), len(eaten))
    for k, (x, title) in enumerate(((0.06, "whole leaf: 60 squares"), (W - 0.06 - NX * STEP, "eaten parts: 12 squares"))):
        o = np.array([x, 0.45])

        def p(q, o=o):
            return o + STEP * np.asarray(q, float)
        c.polygon(p(rest), fill=LEAF, color=None)
        for a, b, r in HOLES:
            if k:
                c.circle(p((a, b)), r * STEP, fill="white", color=None, n=40)
        for i in range(NX + 1):
            c.segment(p((i, 0)), p((i, NY)), color="muted", width=0.4)
        for j in range(NY + 1):
            c.segment(p((0, j)), p((NX, j)), color="muted", width=0.4)
        c.polygon(p(rest), color=GREEN, width=1.2)
        if k == 0:
            m = np.hypot(*(out - np.array(BITE)).T) < R * 1.02
            c.path(p(out[m]), color="ink", width=1.1, dash="dashed")
            for q in inside:
                c.circle(p(q), 0.020, fill="ink", color=None, n=12)
        else:
            for a, b, r in HOLES:
                c.circle(p((a, b)), r * STEP, color=GREEN, width=1.2, n=40)
            for u, v in eaten:
                for m in (-1, 1):
                    c.segment(p((u - 0.24, v - 0.24 * m)), p((u + 0.24, v + 0.24 * m)), color="accent", width=1.4)
        say(c, x + NX * STEP / 2, 0.23, title)
