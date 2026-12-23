"""F2, Chapter 12, fig:enzyme-fit. One turn of an enzyme: substrate binds, reacts, products leave, enzyme unchanged."""

import math

from _f2_12 import CODE, protein, w  # noqa: F401
from bhb.figlib import figure


def substrate(c, x, y, split=False):
    if split:
        c.circle((x - 0.42, y + 0.15), 0.13, color="accent", width=0.9, fill="white")
        c.circle((x + 0.42, y + 0.15), 0.13, color="accent", width=0.9, fill="white")
    else:
        c.circle((x - 0.14, y), 0.13, color="accent", width=0.9, fill="white")
        c.circle((x + 0.14, y), 0.13, color="accent", width=0.9, fill="white")
        c.segment((x - 0.02, y), (x + 0.02, y), color="accent", width=0.9)


def burst(c, x, y):
    for a in range(0, 360, 45):
        dx, dy = 0.18 * math.cos(math.radians(a)), 0.18 * math.sin(math.radians(a))
        c.segment((x, y), (x + dx, y + dy), color="ink", width=0.7)


@figure("f2-12-enzyme-fit", size=(w(0.9), 2.7), aspect="auto",
        alt="Three panels left to right showing one turn of an enzyme. In the first, a large rounded protein shape has"
            " a notch, the active site, and a small two-part substrate molecule approaches it. In the second, the"
            " substrate sits in the notch, held snugly, with a small burst mark showing the reaction happening. In the"
            " third, the substrate has split into two product pieces that leave the notch, and the protein is"
            " unchanged, ready again. An arrow runs along the bottom marked the enzyme is unchanged and used again.")
def enzyme_fit(c):
    xs = [1.5, 4.0, 6.5]
    y = 1.6
    # panel 1: substrate approaching
    nx, ny = protein(c, xs[0], y, s=1.0)
    substrate(c, xs[0], y + 1.0)
    c.arrow((xs[0], y + 0.8), (xs[0], y + 0.55), color="muted", width=0.8)
    c.text((xs[0], y + 1.3), "substrate approaches", pos="above", size="footnotesize", color="ink")
    c.text((nx + 0.9, ny), "active site", pos="right", size="scriptsize", color="mutedtext")
    # panel 2: bound and reacting
    nx, ny = protein(c, xs[1], y, s=1.0)
    substrate(c, xs[1], ny + 0.02)
    burst(c, xs[1], ny + 0.02)
    c.text((xs[1], y + 1.3), "held and reacting", pos="above", size="footnotesize", color="ink")
    # panel 3: products leaving, enzyme unchanged
    nx, ny = protein(c, xs[2], y, s=1.0)
    substrate(c, xs[2], y + 1.0, split=True)
    c.arrow((xs[2], y + 0.55), (xs[2], y + 0.8), color="muted", width=0.8)
    c.text((xs[2], y + 1.3), "products leave", pos="above", size="footnotesize", color="ink")
    # the cycle arrow along the bottom
    c.arrow((0.7, 0.35), (7.3, 0.35), color="accent", width=0.9)
    c.text((4.0, 0.2), "the enzyme is unchanged and used again", pos="below", size="footnotesize", color="accent")
