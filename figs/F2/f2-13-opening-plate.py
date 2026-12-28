"""F2, Chapter 13, fig:opening-plate. Berthollet's soda lakes: the same reaction runs both ways."""

import math

from _f2_13 import CODE, SKIN, flask, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def palm(c, x, y, high):
    """A palm with its foot at (x, y)."""
    c.path([(x, y), (x + 0.03, y + 0.5 * high), (x + 0.1, y + high)], color="#8a6b45", width=2.6)
    for a, long in ((165, 0.3), (130, 0.27), (90, 0.2), (50, 0.27), (15, 0.3), (195, 0.22), (-15, 0.22)):
        t = math.radians(a)
        dx, dy = long * math.cos(t), long * math.sin(t)
        c.spline([(x + 0.1, y + high), (x + 0.1 + 0.6 * dx, y + high + 0.75 * dy + 0.06), (x + 0.1 + dx, y + high + dy - 0.05)],
                 color="plastid", width=2.0)


def chemist(c, x, y):
    """A chemist who stoops to the right, with his feet at (x, y). His scraper touches the ground at (x + 0.6, y)."""
    for a in (-0.02, 0.12):
        c.path([(x + a + 0.05, y), (x + a - 0.02, y), (x + a, y + 0.2), (x + 0.06, y + 0.38)], width=2.6)
    c.polygon([(x - 0.04, y + 0.34), (x - 0.12, y + 0.16), (x - 0.02, y + 0.2), (x + 0.14, y + 0.32), (x + 0.4, y + 0.52),
               (x + 0.36, y + 0.68), (x + 0.2, y + 0.64), (x + 0.04, y + 0.5)], fill=tint("dna", 0.25), width=0.9)
    c.circle((x + 0.49, y + 0.69), 0.075, fill=SKIN, width=0.9)
    c.polygon([(x + 0.37, y + 0.74), (x + 0.62, y + 0.72), (x + 0.57, y + 0.8), (x + 0.53, y + 0.91), (x + 0.42, y + 0.92), (x + 0.42, y + 0.8)],
              fill=tint("ink", 0.15), width=0.8)
    c.path([(x + 0.34, y + 0.55), (x + 0.42, y + 0.34), (x + 0.52, y + 0.2)], color=tint("dna", 0.25), width=3.0)
    c.segment((x + 0.52, y + 0.2), (x + 0.62, y + 0.02), width=1.6)


@figure("f2-13-opening-plate", size=(w(1), 2.9),
        alt="Two scenes joined by a wide double-headed arrow. On the left, a shallow salt lake in the Egyptian"
            " desert, with a white crust of soda along its shore and palm trees behind. A chemist in early"
            " nineteenth-century dress stoops to scrape the crust. On the right, a laboratory flask in which the same"
            " reaction runs the other way: soda and a calcium salt go in, and limestone and salt come out. A label"
            " under the arrow reads the same reaction runs both ways, and which way depends on how much of each"
            " substance is present.")
def opening_plate(c):
    # the sand, the lake and the crust along its shore
    c.polygon([(0, 0), (2.5, 0), (2.5, 0.95), (1.9, 1.0), (1.2, 0.93), (0.5, 1.0), (0, 0.95)], fill="#f1e2c0", color=None)
    c.path([(0, 0.95), (0.5, 1.0), (1.2, 0.93), (1.9, 1.0), (2.5, 0.95)], color="muted", width=0.8)
    shore = [(0, 0.78), (0.45, 0.76), (0.95, 0.66), (1.3, 0.46), (1.75, 0.3), (2.5, 0.22)]
    c.polygon([(0, 0.05)] + shore + [(2.5, 0.05)], fill=tint("water", 0.45), color=None)
    crust = [(a, b + 0.045 + 0.02 * (-1) ** i) for i, (a, b) in enumerate(shore)]
    c.polygon(crust + [(a, b - 0.035) for a, b in shore[::-1]], fill="white", color="muted", width=0.8)
    palm(c, 0.3, 0.92, 0.62)
    palm(c, 0.85, 0.9, 0.5)
    chemist(c, 0.98, 0.6)
    c.text((1.25, 1.95), "a salt lake in Egypt", pos="above")
    c.text((1.72, 0.5), "soda crust", pos="right")
    lines(c, (1.25, -0.04), r"limestone + salt\\give soda", pos="below", gap=0)
    # the same reaction the other way in the laboratory
    c.arrow((2.62, 0.75), (3.5, 0.75), color="accent", width=2.6, both=True)
    flask(c, 4.35, 0.5, 0.42)
    c.text((4.35, 1.95), "a laboratory flask", pos="above")
    lines(c, (4.35, 1.55), r"soda +\\a calcium salt", pos="above", gap=0)
    c.arrow((4.35, 1.5), (4.35, 1.2), width=1.2)
    lines(c, (4.35, -0.04), r"limestone + salt\\come out", pos="below", gap=0)
    lines(c, (2.6, -0.48), r"the same reaction runs both ways, and which way\\depends on how much of each substance is present",
          pos="below", gap=0, color="accent")
