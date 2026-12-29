"""E4, Chapter 10, fig:e4-10-summary (summary.md). The chapter on one page: the bones, the use, the dates and the genes."""

import math

import numpy as np

from _e4_10 import CLEAR, CODE, GREY, PALE, SKIN, acantho_body, acanthostega, eusthenopteron, finger, frame, helix, oval, paddle, say, tiktaalik, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
M, MIDDLE = 2.62, 1.75


@figure("e4-10-summary", size=(W, H), aspect="equal",
        alt="Four fields. The bones: three small limbs in a row, a fin with a wide fan of rays, a fin with short rays and a hand with eight digits, with the same two colours for the one bone"
            " and the two bones. The use: an animal with a tail fin below a water line, with the words gills, tail fin, digits. The dates: a line from 390 to 359 million years ago with a"
            " hollow sign for the pits and bars for the bones. The genes: a double helix with one arrow to rays and one to digits.")
def summary(c):
    c.view(0, W, 0, H)
    c.segment((M, 0.06), (M, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, MIDDLE), (W - 0.04, MIDDLE), color="muted", width=0.8)
    for x, y, t in ((0.05, H - 0.14, "The bones"), (M + 0.13, H - 0.14, "The use"), (0.05, MIDDLE - 0.17, "The dates"), (M + 0.13, MIDDLE - 0.17, "The genes")):
        say(c, x, y, "\\textbf{" + t + "}", pos="right")
    # the bones: each at a scale of its own
    eusthenopteron(c, frame(0.42, 3.2, 0.13), width=0.45, n=28, ray=0.3)
    tiktaalik(c, frame(1.32, 3.24, 0.056), width=0.4, n=20, ray=0.25)
    acanthostega(c, frame(2.12, 3.2, 0.118), width=0.45)
    for x, t in ((0.42, "wide rays"), (1.32, "short rays"), (2.14, "8 digits")):
        say(c, x, 1.93, t)
    # the use
    x0, x1 = M + 0.12, W - 0.04
    c.polygon([(x0, 1.86), (x1, 1.86), (x1, 3.12), (x0, 3.12)], fill=CLEAR, color=None)
    t = np.linspace(x0, x1, 80)
    c.path([(x, 3.12 + 0.014 * math.sin(14 * x)) for x in t], color="water", width=1.6)
    s = 2.1
    q = acantho_body(c, 2.92, 2.55, s, 0.7)
    for pts, a in (([(0.478, -0.03), (0.472, -0.085), (0.435, -0.118)], (0.125, 0.8, 0.062, 8, 0.1, 0.022, 66, 0)), ([(0.715, -0.03), (0.733, -0.09), (0.765, -0.128)], (0.135, 0.8, 0.07, 8, 0.13, 0.024, 72, 8))):
        c.polygon(paddle(*q(pts), *a)[0], fill=SKIN, color="ink", width=0.6)
        c.polygon(oval(*q([(pts[0][0] - 0.002, -0.013)])[0], 0.088, 0.058), fill=SKIN, color=None)
    say(c, 3.2, 2.88, "tail fin")
    say(c, 4.62, 2.88, "gills")
    say(c, 4.42, 2.0, "digits")
    # the dates
    at = lambda a: 0.3 + (392 - a) / 34 * 2.1  # noqa: E731
    c.segment((at(392), 0.5), (at(358), 0.5), color="ink", width=1.0)
    for a in (390, 380, 370, 360):
        c.segment((at(a), 0.5), (at(a), 0.44), color="ink", width=1.0)
        say(c, at(a), 0.33, str(a))
    say(c, at(375), 0.13, "million years ago")
    x, y, r = at(390), 0.76, 0.085
    c.polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], fill="white", color="ink", width=1.3)
    say(c, x - 0.08, 1.02, "pits", pos="right")
    for a, b, y in ((382, 372, 0.98), (376, 359, 0.7)):
        c.polygon([(at(a), y - 0.06), (at(b), y - 0.06), (at(b), y + 0.06), (at(a), y + 0.06)], fill="membrane", color="ink", width=0.7)
    say(c, at(377), 1.2, "\\textit{Tiktaalik}")
    say(c, at(365), 0.89, "limbs")
    # the genes
    helix(c, 3.3, 0.92, 0.9, 0.26, 1.5, 1.4)
    say(c, 3.3, 0.6, "hox13")
    c.arrow((3.86, 1.0), (4.24, 1.2), width=1.2, color="ink")
    c.arrow((3.86, 0.84), (4.24, 0.62), width=1.2, color="ink")
    root = np.array([4.28, 1.24])
    fan = [root + 0.36 * np.array([math.cos(a), math.sin(a)]) for a in np.radians(np.linspace(-32, 32, 9))]
    c.polygon([root, *fan], fill=PALE, color=None)
    for p in fan:
        c.path([root + 0.2 * (p - root), p], color=GREY, width=0.7)
    say(c, 4.74, 1.24, "rays", pos="right")
    fan8(c, 4.3, 0.55)
    say(c, 4.74, 0.55, "digits", pos="right")


def fan8(c, x, y):
    at = frame(x, y, 0.09, turn=90)
    for k in np.linspace(-62, 62, 8):
        a = math.radians(k)
        finger(c, at, (1.7 * math.sin(a), -1.7 * math.cos(a)), k, 2.2, 0.42, 3, 0.4)
