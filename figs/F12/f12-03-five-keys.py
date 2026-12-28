"""F12, Chapter 3, fig:f12-03-five-keys (06-five-keys-and-when-to-get-help.md). The five keys to safer food of the World Health Organization, in our own drawings."""

import numpy as np

from _f12_03 import FAINT, PALE, WATER, board, chicken, closed, fridge, head, lettuce, line, oval, pot, put, say, tap, thermo, w, washing, waves
from bhb.figlib import figure

W, H = w(1), 2.40
PW = W / 5


def glass(c, x, y):
    c.polygon([(x - 0.14, y + 0.30), (x - 0.115, y + 0.02), (x + 0.115, y + 0.02), (x + 0.14, y + 0.30)], fill=WATER, color=None)
    c.path([(x - 0.17, y + 0.46), (x - 0.13, y), (x + 0.13, y), (x + 0.17, y + 0.46)], color="ink", width=1.3)
    c.path([(x - 0.14, y + 0.30), (x + 0.14, y + 0.30)], color="ink", width=0.7)


def apple(c, x, y, s):
    half = [(0, 0.32), (0.16, 0.425), (0.32, 0.40), (0.45, 0.25), (0.485, 0.04), (0.43, -0.20), (0.31, -0.39), (0.17, -0.455), (0, -0.40)]
    p = np.array(half + [(-u, v) for u, v in half[::-1]][1:-1]) * s + [x, y + 0.455 * s]
    c.polygon(closed(*p, n=5), fill=PALE, color="ink", width=1.1)
    line(c, (x, y + 0.76 * s), (x + 0.02 * s, y + 0.88 * s), (x + 0.08 * s, y + 1.0 * s), width=1.8)


@figure("f12-03-five-keys", size=(W, H), aspect="equal",
        alt="Five panels in a row, each with a number, a picture and a few words. 1, keep clean: two hands under a tap. 2, raw and cooked apart: two boards, one with a chicken and "
            "one with a leaf. 3, cook it through: a pot with steam and a thermometer; 70 degrees in the middle. 4, keep it cold or hot: a refrigerator, below 5, and a pot, above "
            "60. 5, safe water and safe food: a glass of water and an apple.")
def keys(c):
    c.view(0, W, 0, H)
    words = [("Keep", "clean"), ("Raw and", "cooked apart"), ("Cook it", "through"), ("Keep it", "cold or hot"), ("Safe water,", "safe food")]
    for i, (a, b) in enumerate(words):
        x = PW * (i + 0.5)
        c.rounded_rect(PW * i + 0.025, 0.02, PW * (i + 1) - 0.025, H - 0.02, 0.07, color="muted", width=0.8, fill="white")
        c.circle((x, H - 0.22), 0.13, fill=FAINT, color="ink", width=1.0)
        head(c, x, H - 0.22, str(i + 1))
        head(c, x, 0.44, a)
        head(c, x, 0.23, b)
    x = PW * 0.5
    tap(c, x - 0.04, 1.62, 0.36, water=0.66)
    washing(c, x - 0.03, 1.22, 0.54, 0.9)
    x = PW * 1.5
    board(c, x, 1.40, 0.74)
    chicken(c, put(x - 0.03, 1.40, 0.62), 0.9)
    board(c, x, 0.78, 0.74)
    lettuce(c, put(x, 0.80, 0.62), 0.9)
    x = PW * 2.5
    pot(c, x - 0.12, 0.74, 0.50, 0.38, lid=False)
    waves(c, x - 0.12, 1.20, 0.30, 0.30, 3)
    thermo(c, x + 0.34, 0.74, 0.62, 0.72)
    say(c, x, 1.70, "70 °C")
    x = PW * 3.5
    fridge(c, x - 0.27, 0.74, 0.36, 0.74, 0.8, 3)
    pot(c, x + 0.24, 0.74, 0.32, 0.26, k=0.8)
    waves(c, x + 0.24, 1.14, 0.18, 0.18, 3, 0.8)
    say(c, x - 0.26, 1.68, "below 5")
    say(c, x + 0.24, 1.50, "above 60")
    x = PW * 4.5
    glass(c, x - 0.22, 0.80)
    apple(c, x + 0.22, 0.80, 0.42)
    c.polygon(oval(x, 0.76, 0.44, 0.02), fill=PALE, color=None)
