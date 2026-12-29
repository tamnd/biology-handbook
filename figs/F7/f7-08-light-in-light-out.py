"""F7, Chapter 8, fig:f7-08-light-in-light-out. The way of the light through the instrument, with the blank and the sample."""

import numpy as np
from _f7_08 import BLUE, CODE, GREEN, LAMP, PALE, RED, VIOLET, cuvette, inch, lines, say  # noqa: F401
from bhb.figlib import figure


def row(c, y, a, reading, name):
    for k in range(8):
        t = k * np.pi / 4
        c.segment((0.25 + 0.17 * np.cos(t), y + 0.17 * np.sin(t)), (0.25 + 0.24 * np.cos(t), y + 0.24 * np.sin(t)), color="#B98B10", width=1.0)
    c.circle((0.25, y), 0.13, fill=LAMP, color="ink", width=0.9)
    c.segment((0.52, y), (0.95, y), color="muted", width=3.2)
    c.polygon([(0.98, y - 0.17), (1.32, y - 0.17), (1.15, y + 0.17)], fill="#EAF1F6", color="ink", width=0.9)
    for dy, col in ((0.3, VIOLET), (0.2, BLUE), (0.1, GREEN), (0.0, RED)):
        c.segment((1.24, y), (1.72, y + dy), color=col, width=1.4)
    c.segment((1.75, y + 0.35), (1.75, y + 0.05), width=2.6)
    c.segment((1.75, y - 0.05), (1.75, y - 0.35), width=2.6)
    c.segment((1.76, y), (2.52, y), color=RED, width=5.0)
    cuvette(c, 2.72, y - 0.29, a, 0.4, 0.72)
    share = 10 ** (-a)
    c.arrow((2.94, y), (3.62, y), color=RED, width=max(1.2, 5.0 * share))
    c.rounded_rect(3.66, y - 0.2, 3.92, y + 0.2, 0.04, fill=PALE, color="ink", width=1.0)
    c.segment((3.92, y), (4.18, y), width=0.8)
    c.rounded_rect(4.18, y - 0.16, 4.78, y + 0.16, 0.04, fill="white", color="ink", width=1.0)
    c.label((4.48, y), reading, pos="center")
    say(c, 2.72, y - 0.44, name)


@figure(
    "f7-08-light-in-light-out",
    size=(5.0, 2.7),
    alt=(
        "Two rows with the same parts from left to right: a lamp, a prism that spreads its light into colours, a "
        "plate with a slit that lets red through, a square cup, a detector and a display. In the upper row the cup "
        "holds clear water, the blank, and the display shows 800. In the lower row the cup is blue, the red beam "
        "behind it is thin, and the display shows 200."
    ))
def light_in_light_out(c):
    inch(c)
    row(c, 1.3, 0.0, "800", "blank")
    row(c, 0.1, 0.602, "200", "sample")
    for x, words in ((0.25, "lamp"), (1.15, "prism"), (1.75, "slit"), (2.72, "cup"), (3.79, "detector"), (4.6, "reading")):
        say(c, x, 1.86, words)
