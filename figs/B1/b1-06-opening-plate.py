"""B1, Chapter 6, fig:b1-06-opening-plate (index.md). A flask of broth in the evening and in the morning."""

import numpy as np

from _b1_06 import CODE, PALE, head, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.0
WARM = tint("series2", 0.82)
MILK = tint("series2", 0.55)


def flask(c, x, y, cloudy):
    """A conical flask with its foot at (x, y) and the page behind it."""
    # the page
    c.polygon([(x - 0.62, y + 0.02), (x + 0.62, y + 0.02), (x + 0.62, y + 1.12), (x - 0.62, y + 1.12)], fill="white", color="muted", width=0.8)
    for k in range(8):
        c.segment((x - 0.52, y + 0.16 + 0.12 * k), (x + 0.52, y + 0.16 + 0.12 * k), color="ink", width=1.0)
    glass = [(x - 0.13, y + 1.42), (x - 0.13, y + 1.08), (x - 0.50, y + 0.16), (x - 0.45, y + 0.02), (x + 0.45, y + 0.02), (x + 0.50, y + 0.16), (x + 0.13, y + 1.08), (x + 0.13, y + 1.42)]
    top = 0.62
    u = 0.50 - (0.50 - 0.13) * (top - 0.16) / (1.08 - 0.16)
    broth = [(x - u, y + top), (x - 0.50, y + 0.16), (x - 0.45, y + 0.02), (x + 0.45, y + 0.02), (x + 0.50, y + 0.16), (x + u, y + top)]
    c.polygon(broth, fill=MILK if cloudy else WARM, color=None)
    if not cloudy:
        for k in range(4):
            yy = 0.16 + 0.12 * k
            v = 0.50 - (0.50 - 0.13) * max(0, yy - 0.16) / (1.08 - 0.16) - 0.03
            c.segment((x - v, y + yy), (x + v, y + yy), color="ink", width=1.0)
    c.segment((x - u, y + top), (x + u, y + top), color="ink", width=0.8)
    c.path(glass, color="ink", width=1.5)
    c.rounded_rect(x - 0.18, y + 1.30, x + 0.18, y + 1.52, 0.04, fill=tint("ink", 0.55), color="ink", width=0.9)


def scene(c, x0, x1, night):
    c.polygon([(x0, 0.30), (x1, 0.30), (x1, 2.66), (x0, 2.66)], fill=tint("muted", 0.80) if night else tint("muted", 0.93), color=None)
    # the window
    a, b, lo, hi = x0 + 0.16, x0 + 1.06, 1.05, 2.48
    c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=tint("ink", 0.12) if night else "white", color="ink", width=1.6)
    if night:
        c.circle((a + 0.62, hi - 0.36), 0.15, fill="white", color=None)
        c.circle((a + 0.69, hi - 0.31), 0.135, fill=tint("ink", 0.12), color=None)
        for u, v in ((0.16, 0.24), (0.30, 0.55), (0.72, 0.80), (0.18, 1.02), (0.62, 1.20)):
            c.circle((a + u, hi - v), 0.017, fill="white", color=None)
    else:
        for t in np.radians(np.arange(0, 360, 45)):
            d = np.array([np.cos(t), np.sin(t)])
            p = np.array([a + 0.26, lo + 0.40])
            c.segment(p + 0.19 * d, p + 0.27 * d, color="series2", width=1.3)
        c.circle((a + 0.26, lo + 0.40), 0.14, fill=tint("series2", 0.35), color="series2", width=1.0)
    ink = "white" if night else "ink"
    c.segment(((a + b) / 2, lo), ((a + b) / 2, hi), color=ink if night else "ink", width=1.4)
    c.segment((a, (lo + hi) / 2), (b, (lo + hi) / 2), color=ink if night else "ink", width=1.4)
    c.polygon([(a - 0.06, lo - 0.08), (b + 0.06, lo - 0.08), (b + 0.06, lo), (a - 0.06, lo)], fill="white", color="ink", width=0.9)
    # the table
    c.polygon([(x0, 0.30), (x1, 0.30), (x1, 0.52), (x0, 0.52)], fill=tint("series2", 0.60), color="ink", width=1.0)
    flask(c, x1 - 0.74, 0.52, not night)


@figure("b1-06-opening-plate", size=(W, H), aspect="equal",
        alt="Two scenes of the same table by a window. Left, evening: the window is dark with a moon and stars. On the table stands a glass flask with a loose "
            "cap. The broth in it is clear, and a printed page behind the flask can be read through it. Right, morning: the window is pale with a sun. The flask "
            "stands at the same place. Its broth is cloudy, and the lines of the page behind it are hidden.")
def plate(c):
    c.view(0, W, 0, H)
    m = W / 2
    scene(c, 0.02, m - 0.06, True)
    scene(c, m + 0.06, W - 0.02, False)
    head(c, m / 2, 0.13, "in the evening")
    head(c, m + m / 2, 0.13, "in the morning")
