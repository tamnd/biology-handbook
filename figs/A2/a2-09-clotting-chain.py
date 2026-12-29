"""A2, Chapter 9, fig:a2-09-clotting-chain (section 5). The chain of clotting with its loop and its brake."""

import numpy as np

from _a2_09 import WALL, disc, line, oval, plate, say, threads, w
from bhb.figlib import figure, tint

PANELS = 5           # one station for each step of mech:a2-09-the-chain
W, H = w(1), 3.10
Y = 1.86
THROMBIN = "accent"


def number(c, x, y, k):
    c.circle((x, y), 0.105, fill="white", color="ink", width=0.9)
    say(c, x, y, str(k))


@figure("a2-09-clotting-chain", size=(W, H), aspect="equal",
        alt="A flow diagram with five numbered stations from left to right. 1: a cell outside the vessel carries tissue factor, and one small disc of thrombin stands beside "
            "it. 2: a platelet with helper proteins on its edge. 3: a flood of many small discs of thrombin. 4: a net of fibrin threads with red cells. A thick arrow bends "
            "back from the flood to the helpers, with a plus sign: thrombin speeds up its own making. 5: below, a bar with a minus sign points at the flood: antithrombin "
            "and the whole lining stop it.")
def chain(c):
    c.view(0, W, 0.28, H + 0.28)
    # 1 the spark
    c.polygon(oval(0.52, Y, 0.40, 0.22), fill=WALL, color="membrane", width=1.0)
    c.polygon(oval(0.42, Y, 0.13, 0.09), fill=tint("dna", 0.45), color="dna", width=0.7)
    for x in (0.66, 0.78, 0.54):
        c.path([(x, Y + 0.17), (x, Y + 0.30)], color="rna", width=2.2)
        c.circle((x, Y + 0.32), 0.04, fill="rna", color="rna", width=0.5)
    c.circle((1.06, Y + 0.02), 0.055, fill=THROMBIN, color="ink", width=0.6)
    # 2 the helpers on a platelet
    plate(c, 1.92, Y, 0.22, arms=9, seed=3)
    for a in np.radians((20, 95, 160, 235, 305)):
        x, y = 1.92 + 0.22 * np.cos(a), Y + 0.22 * np.sin(a)
        c.polygon([(x - 0.055, y - 0.055), (x + 0.055, y - 0.055), (x + 0.055, y + 0.055), (x - 0.055, y + 0.055)], fill="white", color="ink", width=0.9)
    # 3 the flood
    rs = np.random.default_rng(5)
    pts = []
    while len(pts) < 26:
        p = np.array([3.18, Y]) + (rs.random(2) - 0.5) * (0.86, 0.72)
        if all(np.hypot(*(p - q)) > 0.125 for q in pts):
            pts.append(p)
            c.circle(tuple(p), 0.055, fill=THROMBIN, color="ink", width=0.6)
    # 4 the net
    threads(c, 4.30, 5.20, Y - 0.36, Y + 0.36, 20, seed=11, width=1.0)
    for x, y in ((4.50, Y + 0.14), (4.84, Y - 0.10), (5.02, Y + 0.18), (4.56, Y - 0.20)):
        disc(c, x, y, 0.10)
    for a, b in ((1.18, 1.52), (2.32, 2.66), (3.70, 4.22)):
        c.arrow((a, Y), (b, Y), color="ink", width=1.8)
    # the loop
    line(c, (3.18, Y + 0.44), (2.98, Y + 0.84), (2.55, Y + 0.98), (2.12, Y + 0.84), (1.95, Y + 0.44), color=THROMBIN, width=2.4, arrow="->")
    c.circle((2.55, Y + 0.98), 0.13, fill="white", color=THROMBIN, width=1.4)
    c.segment((2.475, Y + 0.98), (2.625, Y + 0.98), color="ink", width=1.6)
    c.segment((2.55, Y + 0.905), (2.55, Y + 1.055), color="ink", width=1.6)
    say(c, 2.55, Y + 1.31, "thrombin speeds up its own making")
    # the brake
    c.segment((3.18, 0.62), (3.18, Y - 0.48), color="ink", width=1.8)
    c.segment((2.98, Y - 0.48), (3.38, Y - 0.48), color="ink", width=2.6)
    c.circle((3.18, 0.86), 0.13, fill="white", color="ink", width=1.4)
    c.segment((3.105, 0.86), (3.255, 0.86), color="ink", width=1.6)
    number(c, 1.78, 0.46, 5)
    say(c, 1.94, 0.46, "antithrombin and the whole lining stop it", pos="right")
    for x, y, k, words, two in ((0.10, 1.32, 1, "tissue factor:", "a first trace"), (1.46, 1.32, 2, "helpers sit", "on a platelet"), (4.26, 1.32, 4, "fibrin net", "")):
        number(c, x + 0.02, y, k)
        say(c, x + 0.17, y, words, pos="right")
        if two:
            say(c, x + 0.17, y - 0.18, two, pos="right")
    number(c, 3.42, Y + 0.56, 3)
    say(c, 3.58, Y + 0.56, "a flood of thrombin", pos="right")
