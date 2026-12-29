"""P1, Chapter 2, fig:p1-02-probe (04-turgor-holds-the-leaf.md). The pressure probe in two steps. Not to scale."""

import numpy as np

from _p1_02 import GREY, cell, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 1.95
PW, PH = 2.55, 1.40
OIL = "#F3DD94"
SAPT = tint("water", 0.62)
Y = 0.72


def half(x):
    """Half the inner width of the glass tube: straight, then a narrow tip."""
    return float(np.interp(x, [0.0, 0.95, 1.45, 1.95], [0.16, 0.16, 0.055, 0.022]))


def tube(c, x0, x1, fill):
    xs = np.linspace(x0, x1, 50)
    c.polygon([(x, Y + half(x)) for x in xs] + [(x, Y - half(x)) for x in xs[::-1]], fill=fill, color=None)


def probe(c, border, piston, push):
    c.view(0, PW, 0, PH)
    cell(c, 1.68, 0.30, 2.50, 1.14, wall=3.0, coat=0.07, r=0.12)
    tube(c, piston, border, OIL)
    tube(c, border, 1.95, SAPT)
    xs = np.linspace(0.02, 1.95, 60)
    for m in (1, -1):
        c.path([(x, Y + m * (half(x) + 0.012)) for x in xs], color=GREY, width=1.4)
    c.segment((border, Y - half(border)), (border, Y + half(border)), color="ink", width=1.6)
    c.polygon([(piston - 0.09, Y - 0.15), (piston, Y - 0.15), (piston, Y + 0.15), (piston - 0.09, Y + 0.15)], fill="muted", color="ink", width=0.7)
    if push:
        c.arrow((0.02, Y), (piston - 0.10, Y), color="ink", width=1.4)


@figure("p1-02-probe", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two panels. In each a fine glass tube comes from the left and its tip is inside a plant cell with a wall. Panel a: the border between the yellow oil and "
            "the blue sap lies far back in the tube, because the cell has pushed the oil back. Panel b: a piston at the left end has pushed the border back to the "
            "tip, and a gauge shows the pressure.")
def two(a, b):
    probe(a, 0.98, 0.14, False)
    say(a, 0.52, 0.30, "oil")
    lead(a, (0.52, 0.40), (0.52, 0.64))
    say(a, 1.12, 0.30, "sap")
    lead(a, (1.12, 0.40), (1.12, 0.70))
    say(a, 0.98, 1.18, "border")
    lead(a, (0.98, 1.08), (0.98, 0.90))
    say(a, 2.09, 0.12, "cell")
    a.caption = "the sap pushes in"
    probe(b, 1.86, 0.42, True)
    # the gauge on the oil
    b.path([(0.72, Y + 0.17), (0.72, 1.02)], color=GREY, width=2.4)
    b.circle((0.72, 1.18), 0.19, fill="white", color="ink", width=1.0)
    for t in np.radians(np.arange(-40, 221, 52)):
        b.segment((0.72 + 0.145 * np.cos(t), 1.18 + 0.145 * np.sin(t)), (0.72 + 0.18 * np.cos(t), 1.18 + 0.18 * np.sin(t)), color="ink", width=0.7)
    b.segment((0.72, 1.18), (0.72 + 0.09, 1.18 + 0.10), color="ink", width=1.3)
    b.circle((0.72, 1.18), 0.022, fill="ink", color=None)
    say(b, 0.97, 1.22, "gauge", pos="right")
    say(b, 0.33, 0.30, "piston")
    lead(b, (0.36, 0.40), (0.37, 0.56))
    say(b, 1.12, 0.30, "border at the tip")
    lead(b, (1.30, 0.40), (1.85, 0.69))
    say(b, 2.09, 0.12, "cell")
    b.caption = "the piston pushes back"
