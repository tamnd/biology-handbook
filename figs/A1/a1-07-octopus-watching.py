"""A1, Chapter 7, fig:a1-07-octopus-watching (06). The set-up of Fiorito and Scotto (1992) and the choices in the first test."""

import numpy as np

from _a1_07 import CODE, GREY, PALE, head, line, oval, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.85


def octopus(c, x, y, s, flip=1):
    for k, (u, v) in enumerate(((-0.52, 0.02), (-0.38, -0.05), (-0.20, -0.08), (-0.04, -0.09), (0.12, -0.08), (0.28, -0.07), (0.42, -0.03), (0.54, 0.05))):
        line(c, (x + flip * s * u * 0.25, y + 0.14 * s), (x + flip * s * u * 0.75, y + (0.02 if k % 2 else 0.05) * s), (x + flip * s * u * 1.1, y + (v + 0.03) * s), color=GREY, width=3.0)
    c.polygon(oval(x - flip * 0.06 * s, y + 0.36 * s, 0.21 * s, 0.26 * s, angle=12 * flip), fill=GREY, color="ink", width=0.6)
    c.polygon(oval(x + flip * 0.05 * s, y + 0.17 * s, 0.16 * s, 0.10 * s), fill=GREY, color=None)
    c.circle((x + flip * 0.10 * s, y + 0.21 * s), 0.035 * s, fill="white", color="ink", width=0.7)


@figure("a1-07-octopus-watching", size=(W, H), aspect="equal",
        alt="Left, two tanks with a clear wall between them. In one an octopus reaches for a red ball that lies beside a white ball; in the other an octopus watches. Right, three bars of "
            "choices in the first test. Those that watched red: 129 red, 13 white, 8 no attack. Those that watched white: 7 red, 49 white, 14 no attack. Those that watched nothing: "
            "39 red, 34 white, 17 no attack.")
def watching(c):
    c.view(0, W, 0, H)
    head(c, 1.12, H - 0.14, "the lesson")
    c.rounded_rect(0.06, 1.18, 2.20, 2.36, 0.05, color="ink", width=1.2, fill="white")
    c.segment((1.20, 1.18), (1.20, 2.36), color="ink", width=1.4, dash="dashed")
    octopus(c, 0.72, 1.36, 0.76, -1)
    c.circle((0.22, 1.32), 0.085, fill="accent", color="ink", width=0.9)
    c.circle((0.94, 2.10), 0.085, fill="white", color="ink", width=0.9)
    octopus(c, 1.70, 1.36, 0.76, -1)
    say(c, 0.62, 1.00, "trained")
    say(c, 1.72, 1.00, "watches")
    c.arrow((1.20, 0.60), (1.20, 1.13), width=0.9)
    say(c, 1.20, 0.48, "clear wall")
    head(c, 3.98, H - 0.14, "choices in the first test")
    x0, wide = 2.66, 2.58
    for y, name, parts in ((2.02, "watched red", (129, 13, 8)), (1.36, "watched white", (7, 49, 14)), (0.70, "watched nothing", (39, 34, 17))):
        say(c, x0, y + 0.27, name, pos="right")
        say(c, x0 + wide, y + 0.27, f"{sum(parts)} trials", pos="left")
        x = x0
        for n, f, col in zip(parts, ("accent", "white", PALE), ("white", "ink", "ink"), strict=True):
            d = wide * n / sum(parts)
            c.polygon([(x, y - 0.13), (x + d, y - 0.13), (x + d, y + 0.13), (x, y + 0.13)], fill=f, color="ink", width=0.8)
            say(c, x + d / 2, y, str(n), color=col)
            x += d
    for x, f, name in ((2.66, "accent", "red"), (3.32, "white", "white"), (4.14, PALE, "no attack")):
        c.polygon([(x, 0.20), (x + 0.16, 0.20), (x + 0.16, 0.34), (x, 0.34)], fill=f, color="ink", width=0.7)
        say(c, x + 0.21, 0.27, name, pos="right")
