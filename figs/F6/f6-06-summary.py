"""F6, Chapter 6, fig:f6-06-summary (summary.md). The round of a test, and the net in the river."""

import numpy as np

from _f6_06 import GLASS, balance, glass, head, maize, moth, pencil, rim, say, sheet, small_fish, tick, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.58


def turn(c, p, q, m):
    """A bent arrow from p to q that passes near m."""
    p, q, m = (np.asarray(v, float) for v in (p, q, m))
    u = np.linspace(0, 1, 29)[:, None]
    line = (1 - u) ** 2 * p + 2 * u * (1 - u) * (2 * m - (p + q) / 2) + u**2 * q
    c.path(line[:-6], color="ink", width=1.5)
    c.arrow(line[-7], line[-1], color="ink", width=1.5)


@figure("f6-06-summary", size=(W, H), aspect="equal",
        alt="A round of four stations joined by arrows, with a maize plant in the middle: a sheet with a pencil, the wanted answer by hand; a sheet with the lines of a program; a balance that compares two values; a magnifying glass over a "
            "moth, the search for a fault. From the balance an arrow also leads out to a net in a river, with one fish that swims past it.")
def summary(c):
    c.view(0, W, 0, H)
    left, right, top, low = 0.80, 3.05, 2.78, 0.92
    maize(c, 1.93, 1.36, 1.02)
    # the wanted answer, by hand
    sheet(c, left - 0.24, top - 0.34, 0.50, 0.66)
    head(c, left - 0.03, top - 0.04, "5")
    pencil(c, left + 0.09, top - 0.14, 0.52, 48)
    say(c, left, top + 0.52, "the wanted answer")
    # the program
    sheet(c, right - 0.27, top - 0.34, 0.54, 0.66, rows=((0, 0.60), (1, 0.50), (2, 0.42), (1, 0.12), (0, 0.10)))
    say(c, right, top + 0.52, "the program")
    # the balance
    g = balance(c, right, low - 0.32, 0.92)
    tick(c, *g.mean(axis=0), 0.12, width=1.4)
    say(c, right, 0.30, "compare")
    # the moth
    glass(c, left - 0.02, low, 0.34, -140, fill=GLASS)
    moth(c, left - 0.02, low + 0.01, 0.55, 12)
    rim(c, left - 0.02, low, 0.34)
    say(c, left + 0.06, 0.30, "look for the fault")
    turn(c, (1.42, 2.88), (2.64, 2.88), (2.03, 2.97))
    turn(c, (right + 0.10, 2.34), (right + 0.10, 1.68), (right + 0.16, 2.01))
    turn(c, (2.52, 0.86), (1.30, 0.86), (1.91, 0.78))
    turn(c, (left - 0.02, 1.40), (left - 0.02, 2.32), (left - 0.10, 1.86))
    # the river with the net
    c.arrow((right + 0.50, 0.92), (4.05, 1.16), color="ink", width=1.5)
    x0, x1, y0, y1 = 4.02, 5.22, 1.22, 2.72
    y = np.linspace(y0, y1, 40)
    a, b = x0 + 0.05 * np.sin(4.2 * y), x1 - 0.03 + 0.05 * np.sin(4.2 * y + 0.5) - 0.03
    c.polygon(np.vstack([np.stack([a, y], 1), np.stack([b, y], 1)[::-1]]), fill=tint("water", 0.80), color=None)
    c.path(np.stack([a, y], 1), color="water", width=1.4)
    c.path(np.stack([b, y], 1), color="water", width=1.4)
    for u, v in ((4.22, 2.52), (4.85, 2.58), (4.28, 1.38), (4.86, 1.36)):
        c.path([(u + 0.10 * k, v + 0.018 * np.sin(6 * k)) for k in np.linspace(-1, 1, 14)], color="water", width=0.7)
    # the net: a bag on a ring with its pole over the left bank
    ring = np.array([(0.24 * np.cos(t), 0.075 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 41)]) + (4.40, 2.10)
    bag = np.vstack([[(4.16, 2.10)], sh.spline([(4.16, 2.10), (4.22, 1.80), (4.40, 1.66), (4.58, 1.80), (4.64, 2.10)], 8), [(4.64, 2.10)]])
    c.polygon(bag, fill="white", color="ink", width=0.9)
    for k in np.linspace(-0.75, 0.75, 6):
        c.path([(4.40 + 0.24 * k, 2.10 - 0.07 * np.sqrt(1 - k * k)), (4.40 + 0.13 * k, 1.68 + 0.10 * k * k)], color="muted", width=0.5)
    for v, r in ((1.96, 0.222), (1.86, 0.195), (1.77, 0.145)):
        c.path([(4.40 + r * np.cos(t), v + 0.05 * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 16)], color="muted", width=0.5)
    c.polygon(ring, fill=tint("water", 0.60), color="ink", width=1.4)
    c.segment((4.20, 2.14), (3.72, 2.62), color="membrane", width=2.6)
    small_fish(c, 4.90, 1.60, 0.38, fill=tint("accent", 0.55), mirror=True)
    say(c, 4.60, 2.94, "not tested")
