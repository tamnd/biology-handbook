"""M1, Chapter 7, fig:m1-07-vitamin-c (section 5). The iron of prolyl 4-hydroxylase: the normal turn, the idle turn and vitamin C."""

import math

import numpy as np

from _m1_07 import ball, curve, inch, say, sh, tint
from bhb.figlib import figure

PANELS = 4
W, H = 5.29, 3.55
PW, PH = 2.54, 1.34
IRON = np.array([1.17, 0.42])


def enzyme(c, charge, hot=False):
    """A rounded body with a groove in its top and an iron atom at the foot of the groove."""
    body = sh.spline([(0.52, 0.30), (0.62, 0.72), (0.84, 0.80), (0.93, 0.66), (0.98, 0.45), (1.17, 0.34), (1.36, 0.45), (1.41, 0.66), (1.50, 0.80), (1.72, 0.72),
                  (1.82, 0.30), (1.60, 0.06), (1.17, 0.02), (0.74, 0.06)], 12, closed=True)
    c.path(body, closed=True, fill=tint("protein", 0.74), color="protein", width=1.2)
    ball(c, *IRON, 0.215, "accent" if hot else "white", "accent" if hot else "ink", 1.2)
    c.text(IRON, r"$\mathrm{Fe^{%s}}$" % charge, pos="center", color="white" if hot else "ink")


def chain(c, oxygen):
    """A stretch of collagen chain with the ring of a proline over the iron."""
    y, x = 1.02, IRON[0]
    c.path(curve([(0.30, 1.13), (0.62, 1.03), (0.95, y + 0.03), (x, y + 0.02), (1.40, y + 0.03), (1.74, 1.03), (2.06, 1.13)]), color="ink", width=3.4)
    ring = [(x + 0.125 * math.cos(math.radians(90 + 72 * k)), y - 0.08 + 0.125 * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    c.path(ring, closed=True, fill="white", color="ink", width=1.4)
    if oxygen:
        c.path([ring[4], (x + 0.38, y + 0.17)], color="accent", width=1.8)
        c.text((x + 0.36, y + 0.21), r"\textbf{OH}", pos="right", color="accent", gap=0)


def leaves(c):
    c.arrow((1.60, 0.42), (2.02, 0.42), color="accent", width=1.8)
    say(c, 2.24, 0.42, r"$\mathrm{CO_2}$")


@figure("m1-07-vitamin-c", size=(W, H), aspect="equal", panels=PANELS, cols=2, share=False,
        alt="Four panels, each with the enzyme as a rounded body with a groove and an iron atom in it. Panel a: a chain with a proline lies over the groove, the iron is "
            "marked 2+, and an O2 molecule and a helper stand beside it. Panel b: the chain now has an OH group, CO2 leaves, and the iron is marked 2+. Panel c: no chain "
            "is in the groove, CO2 leaves, and the iron is marked 3+. Panel d: vitamin C gives an electron to the iron, which is marked 2+ again.")
def vitamin_c(a, b, d, e):
    for c in (a, b, d, e):
        inch(c, PW, PH)
    a.caption = "all in place"
    enzyme(a, "2+")
    chain(a, False)
    ball(a, 2.02, 0.80, 0.075, "white")
    ball(a, 2.13, 0.80, 0.075, "white")
    say(a, 2.38, 0.80, r"$\mathrm{O_2}$")
    a.rounded_rect(0.02, 0.68, 0.56, 0.90, 0.10, fill="white", color="ink", width=1.0)
    say(a, 0.29, 0.79, "helper")
    b.caption = "the normal turn"
    enzyme(b, "2+")
    chain(b, True)
    leaves(b)
    d.caption = "the idle turn"
    enzyme(d, "3+", True)
    leaves(d)
    e.caption = "vitamin C frees the iron"
    enzyme(e, "2+")
    e.rounded_rect(1.62, 0.98, 2.46, 1.24, 0.12, fill=tint("accent", 0.85), color="accent", width=1.2)
    say(e, 2.04, 1.11, "vitamin C")
    e.path(curve([(1.58, 1.11), (1.28, 1.05), (1.17, 0.68)]), color="accent", width=1.8, arrow="->")
    say(e, 1.02, 1.05, r"$\mathrm{e^-}$")
