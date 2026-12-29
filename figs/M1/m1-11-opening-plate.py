"""M1, Chapter 11, fig:m1-11-opening-plate (index.md). A bench of 1912: the water bath, the flasks of soda, the polarimeter and its dial.
The paper names the parts; their shapes are drawn as such instruments look and show no single instrument."""

import math

from _m1_11 import FAINT, PALE, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
WOOD, DARK = tint("membrane", 0.78), tint("membrane", 0.55)
BRASS, SHADE = tint("series2", 0.55), tint("series2", 0.25)
WATER, SUGAR = tint("water", 0.80), tint("water", 0.55)


def flask(c, x, y, s, level, fill, body="white"):
    """A conical flask: foot at y, scale s, liquid to the share `level` of the cone."""
    half, neck, cone, top = 0.36 * s, 0.10 * s, 0.62 * s, 0.86 * s
    at = lambda h: half - (half - neck) * h / cone
    h = level * cone
    c.polygon([(x - half, y), (x + half, y), (x + neck, y + cone), (x + neck, y + top), (x - neck, y + top), (x - neck, y + cone)], fill=body, color=None)
    c.polygon([(x - half, y), (x + half, y), (x + at(h), y + h), (x - at(h), y + h)], fill=fill, color=None)
    c.path([(x - neck, y + top), (x - neck, y + cone), (x - half, y), (x + half, y), (x + neck, y + cone), (x + neck, y + top)], color="ink", width=1.1)
    c.path([(x - neck - 0.03 * s, y + top), (x + neck + 0.03 * s, y + top)], color="ink", width=1.4)


@figure("m1-11-opening-plate", size=(W, H), aspect="equal",
        alt="A wooden bench. At the left a glass water bath holds a conical flask of sugar solution, with a thermometer beside it. In the middle stand five small "
            "flasks in a row, each with a little liquid, and a pipette hangs over one of them. At the right a long brass polarimeter on a stand points from a "
            "lamp at its left end to an eyepiece at its right end, and a glass tube lies in it. Above, a round inset shows the dial with degree marks and a pointer.")
def plate(c):
    c.view(0, W, 0, H)
    top = 0.72
    c.polygon([(0.0, top), (W, top), (W, top - 0.13), (0.0, top - 0.13)], fill=WOOD, color="ink", width=1.1)
    c.polygon([(0.0, top - 0.13), (W, top - 0.13), (W, 0.02), (0.0, 0.02)], fill=DARK, color="ink", width=1.0)
    for x in (1.76, 3.52):
        c.path([(x, top - 0.13), (x, 0.02)], color="ink", width=0.7)
    for x in (0.88, 2.64, 4.40):
        c.circle((x, 0.33), 0.045, fill=BRASS, color="ink", width=0.8)
    # the water bath: a glass tank with water, a flask on a ring, a thermometer
    x0, x1, y0, y1 = 0.12, 1.66, top, 1.98
    c.polygon([(x0, y0), (x1, y0), (x1, y1 - 0.20), (x0, y1 - 0.20)], fill=WATER, color=None)
    flask(c, 0.80, 0.86, 1.22, 0.60, SUGAR)
    c.path([(0.42, 0.86), (1.18, 0.86)], color="ink", width=1.6)
    for x in (0.46, 1.14):
        c.path([(x, 0.86), (x, y0)], color="ink", width=1.2)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=1.6)
    c.path([(x0, y1 - 0.20), (0.66, y1 - 0.20)], color="water", width=0.9)
    c.path([(0.94, y1 - 0.20), (x1, y1 - 0.20)], color="water", width=0.9)
    c.rounded_rect(1.40, 0.98, 1.47, 2.42, 0.03, fill="white", color="ink", width=0.8)
    c.path([(1.435, 1.02), (1.435, 1.78)], color="energy", width=1.8)
    c.circle((1.435, 0.97), 0.055, fill="energy", color="ink", width=0.8)
    say(c, 0.10, 2.72, "water bath, 25 °C", pos="right", gap=0)
    lead(c, (0.36, 2.60), (0.36, 1.84))
    # five small flasks of soda and the pipette
    xs = [1.92 + 0.335 * k for k in range(5)]
    for k, x in enumerate(xs):
        flask(c, x, top, 0.46, 0.55 if k < 3 else 0.25, tint("series3", 0.65))
    x = xs[2]
    c.path([(x, 1.14), (x, 1.44)], color="ink", width=1.6)
    c.polygon([(x - 0.045, 1.44), (x + 0.045, 1.44), (x + 0.07, 1.54), (x + 0.07, 1.78), (x + 0.045, 1.88), (x - 0.045, 1.88), (x - 0.07, 1.78), (x - 0.07, 1.54)], fill=SUGAR, color="ink", width=1.0)
    c.path([(x, 1.88), (x, 2.36)], color="ink", width=1.6)
    say(c, 2.06, 2.72, "sample", pos="right", gap=0)
    lead(c, (2.36, 2.60), (x - 0.09, 1.70))
    say(c, 1.88, 1.40, "soda", pos="right", gap=0)
    lead(c, (2.02, 1.29), (1.95, 0.88))
    # the polarimeter: stand, trough with the tube, lamp, eyepiece with its disc
    y = 1.62
    c.polygon([(4.10, top), (4.90, top), (4.62, top + 0.14), (4.38, top + 0.14)], fill=BRASS, color="ink", width=1.1)
    c.polygon([(4.45, top + 0.14), (4.55, top + 0.14), (4.55, y - 0.10), (4.45, y - 0.10)], fill=BRASS, color="ink", width=1.0)
    c.polygon([(3.86, y - 0.10), (4.94, y - 0.10), (4.94, y + 0.10), (3.86, y + 0.10)], fill=BRASS, color="ink", width=1.2)
    c.polygon([(3.98, y - 0.035), (4.80, y - 0.035), (4.80, y + 0.055), (3.98, y + 0.055)], fill=SUGAR, color="ink", width=0.9)
    c.polygon([(4.94, y - 0.24), (5.02, y - 0.24), (5.02, y + 0.24), (4.94, y + 0.24)], fill=SHADE, color="ink", width=1.0)
    c.polygon([(5.02, y - 0.06), (5.20, y - 0.045), (5.20, y + 0.045), (5.02, y + 0.06)], fill=BRASS, color="ink", width=1.0)
    # the lamp stands left of the tube
    c.polygon([(3.50, top), (3.80, top), (3.72, top + 0.10), (3.70, 1.44), (3.60, 1.44), (3.58, top + 0.10)], fill=PALE, color="ink", width=1.0)
    c.spline([(3.65, 1.45), (3.58, 1.56), (3.62, 1.68), (3.655, 1.80), (3.70, 1.66), (3.72, 1.55)], closed=True, fill=tint("energy", 0.45), color="energy", width=1.0)
    say(c, 3.60, 2.02, "lamp")
    # the dial, large
    X, Y, R = 4.42, 2.82, 0.60
    lead(c, (4.96, y + 0.24), (X + R * math.cos(-0.72), Y + R * math.sin(-0.72)))
    lead(c, (4.95, y + 0.24), (X + R * math.cos(-1.75), Y + R * math.sin(-1.75)))
    c.circle((X, Y), R, fill="white", color="ink", width=1.6)
    c.circle((X, Y), 0.13, fill=FAINT, color="ink", width=0.9)
    for k in range(-60, 61, 6):
        a = math.radians(90 - k)
        r0 = 0.47 if k % 30 else 0.42
        c.path([(X + r0 * math.cos(a), Y + r0 * math.sin(a)), (X + 0.54 * math.cos(a), Y + 0.54 * math.sin(a))], color="ink", width=0.8 if k % 30 else 1.3)
    a = math.radians(90 - 14)
    c.path([(X - 0.10 * math.cos(a), Y - 0.10 * math.sin(a)), (X + 0.45 * math.cos(a), Y + 0.45 * math.sin(a))], color="energy", width=2.0)
    say(c, X, Y - 0.32, "dial")
