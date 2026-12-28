"""F12, Chapter 10, fig:f12-10-hearing (03-too-high-for-us.md). Hearing ranges at 60 dB of Heffner and Heffner (2007), and the bat of Koay and co-workers (1997)."""

import numpy as np

from _f12_10 import GREY, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.02
X0, STEP = 1.30, 0.865
# lowest note and highest note in hertz; the lower end of the pigeon is open
ROWS = [("pigeon", 100, 5800, "5.8"), ("person", 31, 17600, "17.6"), ("macaque", 28, 34500, "34.5"), ("dog", 67, 45000, "45"), ("cat", 55, 80000, "80"), ("mouse", 2300, 85500, "85.5"),
        ("big brown bat", 850, 120000, "120")]


def at(f):
    return X0 + STEP * (np.log10(f) - 1)


@figure("f12-10-hearing", size=(W, H), aspect="equal",
        alt="Seven horizontal bars on a line from 10 hertz to 100,000 hertz, where each step is ten times the last. Pigeon up to 5.8 kilohertz, with an open lower end. Person 31 hertz to 17.6 "
            "kilohertz, in colour. Macaque 28 hertz to 34.5 kilohertz. Dog 67 hertz to 45 kilohertz. Cat 55 hertz to 80 kilohertz. Mouse 2.3 to 85.5 kilohertz. Big brown bat 0.85 to 120 kilohertz, "
            "drawn as an open bar. A dashed line marks the upper end for people.")
def hearing(c):
    c.view(0, W, 0, H)
    top, dy, half = 2.46, 0.275, 0.085
    base = top - dy * 6 - 0.22
    for d in range(1, 6):
        c.path([(at(10 ** d), base), (at(10 ** d), top + 0.18)], color="muted", width=0.5)
        c.path([(at(10 ** d), base), (at(10 ** d), base - 0.05)], color="ink", width=1.0)
        say(c, at(10 ** d), base - 0.16, ("10", "100", "1,000", "10,000", "100,000")[d - 1])
    c.path([(at(10), base), (at(130000), base)], color="ink", width=1.0)
    c.path([(at(17600), base), (at(17600), top + 0.18)], color="accent", width=1.2, dash="dashed")
    for k, (name, low, high, words) in enumerate(ROWS):
        y = top - dy * k
        say(c, X0 - 0.10, y, name, pos="left")
        a, b = at(low), at(high)
        bar = [(a, y - half), (b, y - half), (b, y + half), (a, y + half)]
        if name == "big brown bat":
            c.polygon(bar, fill="white", color="ink", width=1.2)
        elif name == "pigeon":
            bar = [(at(330), y - half), (b, y - half), (b, y + half), (at(330), y + half)]
            c.polygon(bar, fill=GREY, color=None)
            for u in (at(125), at(170), at(235)):
                c.polygon([(u, y - half), (u + 0.055, y - half), (u + 0.055, y + half), (u, y + half)], fill=GREY, color=None)
        else:
            c.polygon(bar, fill="accent" if name == "person" else GREY, color=None)
        if name == "pigeon":
            c.polygon([(b + 0.06, y - 0.08), (b + 0.30, y - 0.08), (b + 0.30, y + 0.08), (b + 0.06, y + 0.08)], fill="white", color=None)
        say(c, b + (0.09 if name in ("cat", "mouse") else 0.05), y, words, pos="right")
    head(c, W, H - 0.13, "upper end in kilohertz", pos="left")
    say(c, (at(10) + at(100000)) / 2, 0.12, "swings of the air in a second (hertz)")
