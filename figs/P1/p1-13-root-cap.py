"""P1, Chapter 13, fig:p1-13-root-cap (05-gravity-down-and-up.md). A root tip upright and on its side, with starch grains and auxin. A model with few cells, not to scale."""

import numpy as np

from _p1_13 import PALE, Tissue, bent, dots, lead, oval, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
VW, VH = 2.60, 2.48
D = 0.96
COLS = (-0.60, -0.20, 0.20, 0.60)       # the walls of the middle cells of the cap, as parts of the half width
ROWS = (0.685, 0.79, 0.895)


def tip(c, p):
    """The root with its cap. Returns the tissue."""
    t = Tissue(p, D, tip=0.95)
    c.polygon(t.edge(), fill="white", color="ink", width=1.0)
    for u in np.linspace(-1, 1, 9)[1:-1]:
        c.path([t.at(s, u) for s in np.linspace(0, 0.60, 30)], color="ink", width=0.4)
    for k, s in enumerate(np.linspace(0.10, 0.60, 6)):
        c.path([t.at(s, u) for u in np.linspace(-1, 1, 9)], color="ink", width=0.4)
        _ = k
    v = np.linspace(-1, 1, 25)
    rim = [t.at(0.46 + 0.18 * (1 - q * q) ** 0.8, q) for q in v]
    out = [t.at(s, 1) for s in np.linspace(0.46, 1, 40)] + [t.at(s, -1) for s in np.linspace(1, 0.46, 40)]
    c.polygon(np.vstack([rim, out]), fill=PALE, color="ink", width=1.0)
    for a, b in zip(ROWS[:-1], ROWS[1:]):
        for u0, u1 in zip(COLS[:-1], COLS[1:]):
            c.polygon([t.at(a, u0), t.at(a, u1), t.at(b, u1), t.at(b, u0)], fill="white", color="ink", width=0.7)
    return t


def grains(c, t, side):
    """Three grains in each middle cell: at the end towards the tip, or at the side that lies below."""
    for a, b in zip(ROWS[:-1], ROWS[1:]):
        for u0, u1 in zip(COLS[:-1], COLS[1:]):
            for k in (0.2, 0.5, 0.8):
                q = t.at(a + (b - a) * k, u0 + (u1 - u0) * 0.83) if side else t.at(b - (b - a) * 0.22, u0 + (u1 - u0) * k)
                c.circle(tuple(q), 0.026, fill="ink", color=None, n=14)


@figure("p1-13-root-cap", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two root tips cut lengthwise. In panel a the root points down. In the cap at its tip are cells in rows, and in the middle cells dark grains lie on the lower wall, "
            "towards the tip. Dots of auxin are equal on both sides. In panel b the root lies on its side and points right. The grains lie on what is now the lower wall, and "
            "there are more dots of auxin along the lower side. The tip begins to bend down.")
def root_cap(a, b):
    for c in (a, b):
        c.view(0, VW, 0, VH)
    x = 0.86
    t = tip(a, bent(x, 2.44, 2.30, 0, 0, start=-90, n=200))
    grains(a, t, False)
    dots(a, [t.at(s, m * 0.87) for s in (0.15, 0.25, 0.35, 0.45) for m in (1, -1)], 0.03)
    say(a, 1.60, 1.78, "auxin", pos="right")
    lead(a, (1.60, 1.78), t.at(0.25, -0.80))
    say(a, 1.60, 0.98, "cap", pos="right")
    lead(a, (1.60, 0.98), t.at(0.66, -0.80))
    say(a, 1.60, 0.42, "grains", pos="right")
    lead(a, (1.60, 0.42), t.at(0.85, -0.24))
    a.caption = "upright"
    t = tip(b, bent(0.05, 1.42, 1.25, 1.05, -22, 0.0, start=0, n=200))
    grains(b, t, True)
    dots(b, [t.at(s, 0.87) for s in (0.10, 0.18, 0.26, 0.34, 0.42)] + [t.at(s, 0.62) for s in (0.15, 0.25, 0.35, 0.45)] + [t.at(s, -0.87) for s in (0.15, 0.38)], 0.03)
    b.arrow((0.40, 0.72), (0.40, 0.20), color="ink", width=1.4)
    say(b, 0.52, 0.44, "gravity", pos="right")
    b.caption = "on its side"
    _ = oval
