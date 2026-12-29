"""M1, Chapter 10, fig:m1-10-opening-plate (index.md). Sumner's ice chest in 1926, and one drop under the microscope."""

import math

import numpy as np

from _m1_10 import FAINT, GREY, PALE, crystal, lead, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
WOOD = tint("membrane", 0.78)
DARK = tint("membrane", 0.55)
LIQ = tint("water", 0.72)


def block(c, x, y, a, b, d):
    """A block of ice as a box seen from the front and a little from the right and above."""
    c.polygon([(x, y), (x + a, y), (x + a, y + b), (x, y + b)], fill=tint("water", 0.86), color="water", width=0.9)
    c.polygon([(x, y + b), (x + a, y + b), (x + a + d, y + b + d * 0.6), (x + d, y + b + d * 0.6)], fill="white", color="water", width=0.9)
    c.polygon([(x + a, y), (x + a + d, y + d * 0.6), (x + a + d, y + b + d * 0.6), (x + a, y + b)], fill=tint("water", 0.68), color="water", width=0.9)
    for u, v, l in ((0.15, 0.10, 0.16), (0.55, 0.24, 0.20), (0.85, 0.08, 0.14)):
        c.segment((x + u, y + v), (x + u + l, y + v + 0.09), color="white", width=1.2)


@figure("m1-10-opening-plate", size=(W, H), aspect="equal",
        alt="A wooden ice chest with its door open. On the shelf stands a glass cylinder with a funnel and a folded filter paper in it. Drops of a clear "
            "liquid fall from the funnel into the cylinder. A block of ice lies on the shelf above. At the right a round field of view of a microscope shows "
            "many small eight-sided crystals, like two pyramids joined at their bases. A thin line leads from one drop in the cylinder to the round field. A "
            "short bar in the field marks five micrometres.")
def plate(c):
    c.view(0, W, 0, H)
    # the chest: body, opening, shelf, door folded back to the left, feet
    x0, x1, y0, y1 = 0.62, 2.62, 0.18, 3.36
    for x in (x0 + 0.06, x1 - 0.20):
        c.polygon([(x, 0.04), (x + 0.14, 0.04), (x + 0.14, y0), (x, y0)], fill=DARK, color="ink", width=0.8)
    c.rounded_rect(x0, y0, x1, y1, 0.05, fill=WOOD, color="ink", width=1.2)
    for y in (0.27, 3.27):
        c.path([(x0 + 0.05, y), (x1 - 0.05, y)], color=DARK, width=0.8)
    c.polygon([(x0 + 0.14, y0 + 0.16), (x1 - 0.14, y0 + 0.16), (x1 - 0.14, y1 - 0.16), (x0 + 0.14, y1 - 0.16)], fill="white", color="ink", width=1.0)
    a, b = x0 + 0.14, x1 - 0.14
    c.polygon([(a, 2.40), (b, 2.40), (b, 2.47), (a, 2.47)], fill=DARK, color="ink", width=0.8)
    # the door, seen from its edge side
    d = [(x0, y0 + 0.08), (0.10, y0 - 0.10), (0.10, y1 - 0.02), (x0, y1 - 0.08)]
    c.polygon(d, fill=WOOD, color="ink", width=1.2)
    c.polygon([(x0 - 0.10, y0 + 0.24), (0.20, y0 + 0.11), (0.20, y1 - 0.20), (x0 - 0.10, y1 - 0.24)], fill=FAINT, color="ink", width=0.7)
    for y in (0.62, 2.92):
        c.rounded_rect(x0 - 0.05, y - 0.10, x0 + 0.07, y + 0.10, 0.02, fill=GREY, color="ink", width=0.7)
    block(c, a + 0.28, 2.49, 1.00, 0.44, 0.22)
    # the glass cylinder with its liquid
    m, r, foot = 1.62, 0.29, 0.36
    c.polygon([(m - r + 0.02, foot + 0.05), (m + r - 0.02, foot + 0.05), (m + r - 0.02, 0.86), (m - r + 0.02, 0.86)], fill=LIQ, color=None)
    c.polygon(oval(m, 0.86, r - 0.02, 0.045), fill=tint("water", 0.55), color="water", width=0.7)
    c.polygon([(m - r - 0.09, foot - 0.02), (m + r + 0.09, foot - 0.02), (m + r + 0.02, foot + 0.05), (m - r - 0.02, foot + 0.05)], fill=PALE, color="ink", width=0.9)
    for s in (1, -1):
        c.path([(m + s * r, foot + 0.05), (m + s * r, 1.62)], color="ink", width=1.2)
    for y in np.arange(0.60, 1.45, 0.14):
        c.segment((m + r - 0.10, y), (m + r - 0.02, y), color=GREY, width=0.7)
    # the funnel and the folded paper
    c.polygon([(m - 0.46, 2.04), (m + 0.46, 2.04), (m + 0.055, 1.50), (m + 0.055, 1.18), (m - 0.03, 1.13), (m - 0.055, 1.18), (m - 0.055, 1.50)], fill="white", color="ink", width=1.2)
    c.polygon([(m - 0.40, 2.12), (m + 0.40, 2.12), (m + 0.02, 1.57)], fill=tint("membrane", 0.90), color="ink", width=0.8)
    c.polygon([(m - 0.30, 1.98), (m + 0.30, 1.98), (m + 0.02, 1.57)], fill=tint("membrane", 0.62), color=None)
    c.path([(m + 0.02, 1.57), (m + 0.12, 2.12)], color="ink", width=0.6)
    for y in (1.06, 0.95):
        c.polygon(oval(m - 0.03, y, 0.024, 0.036), fill=tint("water", 0.35), color="water", width=0.6)
    # one drop leads to the round field
    X, Y, R = 4.18, 1.86, 0.98
    q = (m + 0.12, 0.66)
    c.circle(q, 0.045, color="ink", fill="white", width=0.9)
    lead(c, (q[0] + 0.03, q[1] + 0.035), (X + R * math.cos(2.62), Y + R * math.sin(2.62)))
    lead(c, (q[0] + 0.035, q[1] - 0.03), (X + R * math.cos(4.18), Y + R * math.sin(4.18)))
    c.circle((X, Y), R, fill="white", color="ink", width=1.6)
    # 5 micrometres are 0.42 in; the crystals are 4 to 5 micrometres across
    spots = [(-0.55, 0.42, 0.18, 10), (-0.12, 0.62, 0.16, -20), (0.36, 0.52, 0.19, 25), (0.66, 0.14, 0.16, -8), (-0.70, -0.04, 0.16, 35), (-0.24, 0.16, 0.20, -5),
             (0.20, 0.06, 0.17, 48), (-0.42, -0.40, 0.19, -30), (0.02, -0.36, 0.17, 15), (0.52, -0.32, 0.18, -40)]
    for x, y, r, t in spots:
        crystal(c, X + x, Y + y, r, t)
    c.path([(X - 0.21, Y - 0.68), (X + 0.21, Y - 0.68)], color="ink", width=2.4)
    say(c, X, Y - 0.81, r"5 µm")
    say(c, X, 0.66, "one drop under the microscope")
