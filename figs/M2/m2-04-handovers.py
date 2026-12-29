"""M2, Chapter 4, fig:m2-04-handovers. Steps 8, 9 and 10: how a poor phosphate comes to make ATP."""

import numpy as np
from _m2_04 import bond, coin, frame, inch, oxygen, phos, pill
from bhb.figlib import figure

R, STEP = 0.105, 0.42


def acid(c, double=False):
    """The chain from the acid group (3|4) down to 1|6; double: C=C between the two lower carbons."""
    ps = [np.array([0.0, -k * STEP]) for k in range(3)]
    bond(c, ps[0], ps[1])
    bond(c, ps[1], ps[2], double, gap=0.03)
    for p, (a, b) in zip(ps, ((3, 4), (2, 5), (1, 6)), strict=True):
        pill(c, p, a, b, R)
    oxygen(c, ps[0], (-0.18, 0.24), R)
    bond(c, (0.05, 0.07), (0.15, 0.19))
    c.label((0.13, 0.25), r"\mathrm{O^{-}}", pos="right", gap=0)
    return ps


def arm(c, p, there=True):
    """The phosphate on its oxygen, to the right of the carbon p; there=False: its empty place."""
    o, q = p + (0.33, 0), p + (0.55 if there else 0.63, 0)
    bond(c, p, o - (0.062, 0))
    c.label(o if there else o - (0.062, 0), r"\mathrm{O}" if there else r"\mathrm{OH}", pos="center" if there else "right",
            gap=0)
    if there:
        bond(c, o + (0.062, 0), q)
        phos(c, q, 0.085)
    else:
        c.circle(q, 0.085, color="muted", width=0.8, dash="dashed")
    return q


@figure("m2-04-handovers", size=(5.29, 2.1), panels=4, alt="Four panels: the phosphate moves from the lowest carbon to"
        " the middle one, water leaves, the phosphate goes to ADP, and pyruvate is left.")
def draw(a, b, d, e):
    for c in (a, b, d, e):
        inch(c)
        frame(c, -0.42, -1.2, 0.72, 0.34)
        ps = acid(c, c in (b, d))
        if c is a:
            q0, q1 = arm(c, ps[2], False), arm(c, ps[1])
            c.arrow(q0 + (-0.02, 0.11), q1 - (0, 0.11), color="muted", width=1.0)
        elif c is b:
            arm(c, ps[1])
            c.arrow((0.20, -2 * STEP), (0.42, -2 * STEP), color="muted", width=1.0)
            c.label((0.43, -2 * STEP), r"\mathrm{H_{2}O}", pos="right")
        elif c is d:
            q = arm(c, ps[1], False)
            coin(c, (0.20, -2.65 * STEP), 2, r=0.085, word=None)
            c.arrow((0.31, -2.65 * STEP), (0.49, -2.65 * STEP), color="ink", width=1.0)
            coin(c, (0.61, -2.65 * STEP), 3, r=0.085, word=None)
            c.spline([q - (0.01, 0.11), (0.50, -1.9 * STEP), (0.41, -2.55 * STEP)], color="muted", width=1.0, arrow="->")
        else:
            oxygen(c, ps[1], ps[1] + (0.36, 0), R + 0.05)
    a.caption, b.caption, d.caption, e.caption = "phosphate moves", "water leaves", "second ATP", "pyruvate"
