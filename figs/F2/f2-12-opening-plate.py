"""F2, Chapter 12, fig:opening-plate. The same milk, warm and cold, after one day: the warm one has soured."""

import math

from _f2_12 import CODE, MILK, WHEY, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def glass(c, x, soured):
    """A glass of milk with the middle of its foot at (x, 0.12)."""
    half = lambda y: 0.36 + 0.08 * (y - 0.12) / 1.3
    c.polygon([(x - half(1.42), 1.42), (x - half(0.12), 0.12), (x + half(0.12), 0.12), (x + half(1.42), 1.42)], fill="white", color=None)
    c.polygon([(x - half(1.2), 1.2), (x - half(0.12), 0.12), (x + half(0.12), 0.12), (x + half(1.2), 1.2)],
              fill=WHEY if soured else MILK, color=None)
    c.segment((x - half(1.2), 1.2), (x + half(1.2), 1.2), color="muted", width=0.8)
    if soured:
        lump = [(1, 0), (0.75, 0.6), (0.1, 0.75), (-0.6, 0.7), (-1, 0.1), (-0.7, -0.6), (0, -0.7), (0.8, -0.55)]
        for a, b, r in ((-0.24, 1.08, 0.12), (0.02, 1.1, 0.13), (0.27, 1.06, 0.11), (-0.12, 0.9, 0.11), (0.15, 0.87, 0.13), (-0.26, 0.72, 0.1),
                        (0.0, 0.66, 0.11), (0.26, 0.62, 0.1), (-0.14, 0.44, 0.1), (0.14, 0.38, 0.09)):
            c.spline([(x + a + r * p, b + r * q) for p, q in lump], closed=True, fill="white", color="muted", width=0.8)
    c.path([(x - half(1.42), 1.42), (x - half(0.12), 0.12), (x + half(0.12), 0.12), (x + half(1.42), 1.42)], width=1.3)


def thermometer(c, x, degrees, colour, words):
    c.rounded_rect(x - 0.045, 0.2, x + 0.045, 1.42, 0.04, fill="white", width=0.8)
    c.circle((x, 0.22), 0.09, fill=colour, width=0.8)
    c.segment((x, 0.22), (x, 0.4 + 0.032 * degrees), color=colour, width=2.4)
    c.text((x + 0.08, 0.4 + 0.032 * degrees), words, pos="right", color=colour)


@figure("f2-12-opening-plate", size=(w(1), 3.0),
        alt="Two glasses of milk side by side with a clock dial between them. The left glass stands in a warm kitchen"
            " at about 25 degrees Celsius; after one day its milk has curdled into lumps and the label reads soured."
            " The right glass stands in a cold fridge at about 4 degrees Celsius; after the same one day its milk is"
            " still smooth and fresh, and a note says it keeps for about five days. A thermometer stands by each"
            " glass. The clock shows that the only difference is the temperature, not the time.")
def opening_plate(c):
    for x, colour, warm, words, title, note in ((0, "energy", 25, "25 °C", "a warm kitchen", "soured after one day"),
                                                (3.12, "water", 4, "4 °C", "a cold fridge", r"still fresh; it keeps for\\about five days")):
        c.rounded_rect(x - 1.0, 0, x + 1.0, 1.65, 0.08, fill=tint(colour, 0.85), color="muted", width=0.8)
        glass(c, x - 0.35, warm > 20)
        thermometer(c, x + 0.4, warm, colour, words)
        c.text((x, 1.68), title, pos="above")
        lines(c, (x, -0.05), note, pos="below", color="accent")
    c.circle((1.56, 0.95), 0.36, fill="white", width=1.2)
    for a in range(12):
        p, q = math.cos(math.tau * a / 12), math.sin(math.tau * a / 12)
        c.segment((1.56 + 0.3 * p, 0.95 + 0.3 * q), (1.56 + 0.34 * p, 0.95 + 0.34 * q), width=0.7)
    c.segment((1.56, 0.95), (1.56, 1.19), width=1.2)
    c.segment((1.56, 0.95), (1.71, 0.86), width=1.6)
    lines(c, (1.56, 0.53), r"one day\\for both", pos="below")
