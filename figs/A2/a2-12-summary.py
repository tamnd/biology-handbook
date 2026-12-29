"""A2, Chapter 12, fig:a2-12-summary. The loop of a breath on one page: five stations and a clock."""

import numpy as np

from _a2_12 import AIR, DARK, MUSCLE, PLASMA, RED, WALL, chest, disc, head, inch, oval, rect, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

ALT = ("One loop with five stations. Air: a chest with the diaphragm moving down and the numbers 160 and 100. Wall: a thin line between air and blood with 1.1 micrometres. "
       "Lung blood: a red cell with 97 of 100 places taken at 95. Muscle: a red cell with 32 of 100 places taken at 20. Back: the ion of hydrogen carbonate on its way to the lung. "
       "In the middle a small wave stands for the clock in the medulla.")
W, H = w(1), 3.42
TOP, LOW = 2.86, 0.98


def go(c, *pts):
    c.path(list(pts), color="accent", width=2.2, arrow="->")


def names(c, x, y, title, words):
    head(c, x, y, title)
    say(c, x, y - 0.19, words)


@figure("a2-12-summary", size=(W, H), alt=ALT)
def summary(c):
    inch(c, W, H)
    # air
    x = 0.75
    chest(c, x, TOP - 0.42, 1.0, low=0.25)
    c.path([(x, TOP - 0.17), (x, TOP - 0.36)], width=1.4, arrow="->")
    names(c, x, 2.28, "air", "160, then 100 mmHg")
    # wall
    x = 2.65
    rect(c, x - 0.36, TOP - 0.32, x - 0.03, TOP + 0.32, fill=AIR, color=None)
    rect(c, x + 0.03, TOP - 0.32, x + 0.36, TOP + 0.32, fill=PLASMA, color=None)
    rect(c, x - 0.03, TOP - 0.32, x + 0.03, TOP + 0.32, fill=WALL, width=0.6)
    disc(c, x + 0.20, TOP + 0.13, 0.12)
    disc(c, x + 0.20, TOP - 0.15, 0.12)
    rect(c, x - 0.36, TOP - 0.32, x + 0.36, TOP + 0.32, fill=None, width=0.8)
    names(c, x, 2.28, "wall", "1.1 µm")
    # lung blood
    x = 4.54
    disc(c, x, TOP, 0.34)
    names(c, x, 2.28, "lung blood", "97 of 100 at 95 mmHg")
    # muscle
    x = 3.90
    for k, y in enumerate((LOW + 0.24, LOW + 0.02, LOW - 0.20)):
        c.polygon(sh.place(sh.capsule(0.80, 0.19, n=120), (x + 0.42, y), 0), fill=MUSCLE, color="ink", width=0.7)
    disc(c, x - 0.30, LOW, 0.28, fill=DARK, dent=tint("energy", 0.45))
    names(c, x, 0.42, "muscle", "32 of 100 at 20 mmHg")
    # back
    x = 1.40
    c.polygon(oval(x, LOW, 0.42, 0.24, n=240), fill=PLASMA, color="ink", width=0.8)
    say(c, x, LOW, r"$\mathrm{HCO_3^-}$")
    names(c, x, 0.42, "back", "carbon dioxide as an ion")
    # the way
    go(c, (1.24, TOP), (2.12, TOP))
    go(c, (3.18, TOP), (4.05, TOP))
    go(c, (4.74, 1.96), (4.74, 1.62), (4.52, 1.38))
    go(c, (3.18, LOW), (2.02, LOW))
    go(c, (0.86, LOW + 0.10), (0.62, 1.32), (0.62, 1.94))
    # the clock
    t = np.linspace(0, 1, 160)
    c.path(np.stack([2.65 + 0.62 * (2 * t - 1), 1.70 + 0.13 * np.sin(6 * np.pi * t)], 1), color="ink", width=1.6)
    say(c, 2.65, 1.42, "the clock in the medulla")
