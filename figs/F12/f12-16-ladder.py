"""F12, Chapter 16, fig:f12-16-ladder (section 2). From a cell in a dish to people, in five rungs."""

import numpy as np

from _f12_16 import FAINT, GREY, RED, SHADE, SOFT, folk, head, oval, say, w
from bhb.figlib import figure
from bhb.figlib.bio import mouse

W, H = w(1), 3.56
L, R = 2.16, 2.66
RUNG = [0.36 + 0.68 * k for k in range(5)]
WORDS = [("1  cells in a dish", "it can touch a cell"), ("2  mice", "it can act in a body"), ("3  a few people", "it might help people"), ("4  many people, two groups by lot", "it helps more than nothing"),
         ("5  several such trials together", "it helped again")]


def dish(c, x, y):
    c.polygon([(x - 0.36, y + 0.14), (x - 0.36, y), *[(x + 0.36 * np.cos(t), y + 0.10 * np.sin(t)) for t in np.radians(np.linspace(180, 360, 30))], (x + 0.36, y + 0.14)], fill="white", color="ink", width=1.0)
    c.polygon(oval(x, y + 0.14, 0.36, 0.10), fill=FAINT, color="ink", width=1.0)
    for a, b in ((-0.20, 0.14), (-0.06, 0.18), (0.08, 0.12), (0.21, 0.16), (-0.08, 0.09)):
        c.polygon(oval(x + a, y + b, 0.05, 0.026, n=20), fill=RED, color="ink", width=0.6)
        c.circle((x + a, y + b), 0.010, fill="ink", color=None)


def two(c, x, y, s):
    for i in range(4):
        folk(c, x - 0.34 + 0.085 * i, y, s, RED, 0.7)
        folk(c, x + 0.09 + 0.085 * i, y, s, "white", 0.7)


def rows(c, x, y, s, n=4):
    """Two groups, each in two rows."""
    for dy in (0.17, 0.0):
        for i in range(n):
            folk(c, x - 0.42 + 0.115 * i, y + dy, s, RED, 0.7)
            folk(c, x + 0.08 + 0.115 * i, y + dy, s, "white", 0.7)


@figure("f12-16-ladder", size=(W, H), aspect="equal",
        alt="A drawing of a ladder with five rungs, and a small picture beside each rung. From bottom to top: 1 cells in a dish, it can touch a cell; 2 mice, it can act in a body; 3 a few people, "
            "it might help people; 4 many people, two groups drawn by lot, it helps more than nothing; 5 several such trials together, it helped again. A bracket shows that the news often starts "
            "at rungs 1 and 2.")
def ladder(c):
    c.view(0, W, 0, H)
    for x in (L, R):
        c.polygon([(x - 0.045, 0.06), (x + 0.045, 0.06), (x + 0.045, H - 0.10), (x - 0.045, H - 0.10)], fill=SOFT, color="ink", width=0.9)
    for y in RUNG:
        c.polygon([(L + 0.045, y - 0.035), (R - 0.045, y - 0.035), (R - 0.045, y + 0.035), (L + 0.045, y + 0.035)], fill=GREY, color="ink", width=0.9)
    x = 1.52
    dish(c, x, RUNG[0] - 0.07)
    mouse(c, at=(x - 0.40, RUNG[1] - 0.16), long=0.52)
    for d in (-0.22, 0.0, 0.22):
        folk(c, x + d, RUNG[2] - 0.22, 0.44, SHADE, 0.9)
    rows(c, x, RUNG[3] - 0.26, 0.30)
    for d, e in ((0.0, 0.11), (-0.10, -0.10), (0.10, -0.30)):
        x0, y0 = x + d, RUNG[4] + e
        c.polygon([(x0 - 0.42, y0 - 0.02), (x0 + 0.42, y0 - 0.02), (x0 + 0.42, y0 + 0.23), (x0 - 0.42, y0 + 0.23)], fill="white", color="ink", width=0.8)
        two(c, x0, y0, 0.20)
    for y, (a, b) in zip(RUNG, WORDS, strict=True):
        head(c, R + 0.14, y + 0.095, a, pos="right")
        say(c, R + 0.14, y - 0.095, b, pos="right")
    c.brace((0.96, RUNG[0] - 0.20), (0.96, RUNG[1] + 0.20), color="accent")
    m = (RUNG[0] + RUNG[1]) / 2
    for k, t in enumerate(("the news", "often starts", "here")):
        say(c, 0.80, m + 0.17 - 0.17 * k, t, pos="left", color="accent")
