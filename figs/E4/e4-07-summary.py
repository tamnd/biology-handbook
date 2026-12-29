"""E4, Chapter 7, fig:e4-07-summary (summary.md). The chapter on one page, in four fields."""

import numpy as np

from _e4_07 import (CODE, DARK, LIVE, MUD, SAND, arthropod, cap, cross, curve, head, leaf, paint, say, trilobite, w)  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.56
MX, MY = W / 2, H / 2


@figure("e4-07-summary", size=(W, H), aspect="equal",
        alt="A page in four fields: tracks, small shells and a trilobite with their dates; an animal between two layers with the words bury, seal, starve, press; a small tree with stem and crown; and a bar from 538.8 to 518 with the words oxygen, hunters, genes, mud.")
def summary(c):
    c.view(0, W, 0, H)
    for x0, x1, y0, y1, words in ((0.02, MX - 0.05, MY + 0.05, H - 0.02, "Before the bodies"), (MX + 0.05, W - 0.02, MY + 0.05, H - 0.02, "How they stayed"),
                                  (0.02, MX - 0.05, 0.02, MY - 0.05, "How to sort them"), (MX + 0.05, W - 0.02, 0.02, MY - 0.05, "How long, and why")):
        c.rounded_rect(x0, y0, x1, y1, 0.08, fill="white", color="muted", width=0.9)
        head(c, x0 + 0.12, y1 - 0.17, words, pos="right")
    # tracks, shells, a trilobite
    y = 2.76
    c.polygon([(0.16, y - 0.16), (0.88, y - 0.16), (0.88, y + 0.16), (0.16, y + 0.16)], fill=MUD, color=None)
    for k in range(3):
        c.path(curve([(0.22 + 0.21 * k, y - 0.06), (0.32 + 0.21 * k, y - 0.02), (0.36 + 0.21 * k, y + 0.16)], 6), color=tint("membrane", 0.35), width=3.6)
    c.segment((0.16, y + 0.16), (0.88, y + 0.16), color="ink", width=0.8)
    paint(c, cap((0, 0), 0.10), 1.16, y, 1)
    c.polygon(leaf((1.36, y - 0.14), 80, 0.28, 0.13), fill=LIVE["part"], color="ink", width=0.8)
    c.polygon(leaf((1.54, y - 0.14), 84, 0.32, 0.05, tip=0.25), fill=LIVE["hard"], color="ink", width=0.8)
    paint(c, trilobite(), 1.84, y, 0.56, width=0.6)
    for x, one, two in ((0.52, "tracks", "539"), (1.34, "small shells", "538"), (2.12, "trilobites", "521")):
        say(c, x, y - 0.32, one)
        say(c, x, y - 0.49, two)
    say(c, MX / 2, 2.03, "million years ago")
    # bury, seal, starve, press
    x0, x1 = MX + 0.22, W - 0.18
    for a, b, f in ((2.36, 2.52, DARK), (2.52, 2.90, MUD), (2.90, 2.97, "white"), (2.97, 3.14, tint("water", 0.84))):
        c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=f, color=None if b > 3 else "ink", width=0.6)
    paint(c, arthropod(), (x0 + x1) / 2 - 0.42, 2.58, 0.80, width=0.7)
    for k, one in enumerate(("bury", "seal", "starve", "press")):
        say(c, x0 + 0.22 + 0.60 * k, 2.10, one)
        if k:
            c.arrow((x0 - 0.18 + 0.60 * k + (0.02 if k != 3 else 0.06), 2.10), (x0 - 0.03 + 0.60 * k + (0 if k != 2 else -0.03), 2.10), color="ink", width=1.0)
    # the tree
    base = 0.80
    c.polygon([(1.50, base), (2.40, 1.28), (2.40, 0.36)], fill=tint("plastid", 0.80), color=None)
    for p in ([(0.20, base), (1.50, base), (2.32, 1.16)], [(1.50, base), (2.32, 0.48)], [(1.90, 0.985), (2.32, 0.84)], [(0.52, base), (0.86, 1.18)], [(1.00, base), (1.34, 1.18)]):
        c.path(p, color="ink", width=1.6)
    cross(c, 0.89, 1.21)
    cross(c, 1.37, 1.21)
    c.circle((1.50, base), 0.05, fill="ink", color="ink", width=0.6)
    say(c, 0.84, 0.60, "stem")
    say(c, 2.02, 0.20, "crown")
    # the bar of time
    x0, x1 = MX + 0.46, W - 0.42
    c.polygon([(x0, 1.02), (x1, 1.02), (x1, 1.18), (x0, 1.18)], fill=LIVE["body"], color="ink", width=0.8)
    say(c, (x0 + x1) / 2, 1.33, "about 20 million years")
    say(c, x0, 0.87, "538.8")
    say(c, x1, 0.87, "518")
    for k, one in enumerate(("oxygen", "hunters", "genes", "mud")):
        say(c, MX + (0.72, 1.92)[k % 2], 0.56 - 0.24 * (k // 2), one)
