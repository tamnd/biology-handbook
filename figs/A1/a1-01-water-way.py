"""A1, Chapter 1, fig:a1-01-water-way (01-the-stone-that-pumps.md). (a) The way of the water through a sponge; (b) the test of
Grant with a drop of mercury. Our own drawing, not to scale."""

import numpy as np

from _a1_01 import CODE, GREEN, ellipse, lines, room, tube, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = 2.6, 2.6
WET = tint("water", 0.72)
M = 1.3                                           # the middle of the sponge
TOP = 1.98                                        # the height of the wide opening


def sponge(c, needle=False):
    """A cut through a piece of sponge with four rooms, its canals and the wide channel."""
    body = [(0.08, 0.38), (0.08, 1.4), (0.35, 1.47), (0.75, 1.44), (1.0, 1.56), (1.1, TOP), (1.5, TOP), (1.6, 1.56), (1.85, 1.44), (2.25, 1.47),
            (2.52, 1.4), (2.52, 0.38)]
    c.polygon(body, fill=tint(GREEN, 0.6), color=tint(GREEN, 0.0), width=1.0)
    c.polygon([(M - 0.13, 0.62), (M - 0.13, TOP + 0.03), (M + 0.13, TOP + 0.03), (M + 0.13, 0.62), (M, 0.5)], fill=WET, color=None)
    for m in (-1, 1):
        for px, x, y in ((0.78, 0.55, 1.02), (1.02, 0.9, 0.68)):
            tube(c, [(M + m * px, 1.465), (M + m * (px + 0.03), 1.3), (M + m * (x + 0.07), y + 0.1)], 0.045, WET)
            tube(c, [(M + m * x, y), (M + m * 0.3, y - 0.03), (M + m * 0.08, y + 0.06)], [0.1, 0.1, 0.13], WET)
            angles = (70, 185) if m > 0 else (110, 355)
            room(c, M + m * x, y, 0.15, n=10, colour=GREEN, skip=angles, water=0.72)
    if needle:
        tube(c, [(M + 0.53, 1.465), (M + 0.3, 1.33), (M + 0.08, 1.2)], 0.06, WET)


@figure("a1-01-water-way", size=(w(1), 2.95), panels=2, cols=2, aspect="equal",
        alt="(a) Cut through a sponge: small arrows enter by pores, canals lead to round rooms with small cells, a wide channel"
            " leads to a large opening with an arrow out. (b) A drop of mercury closes the opening; an arrow leaves a new hole.")
def water_way(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
    sponge(a)
    for m in (-1, 1):
        for px in (0.78, 1.02):
            a.path([(M + m * px, 1.86), (M + m * px, 1.56)], color="water", width=1.0, arrow="->")
    a.path([(M, 1.75), (M, 2.36)], color="water", width=2.4, arrow="->")
    a.text((M, 2.48), "\\strut wide opening")
    a.text((0.4, 2.0), "\\strut pores")
    a.text((2.2, 2.0), "\\strut pores")
    a.segment((0.75, 0.2), (0.42, 0.5), color="muted", width=0.6)
    a.text((0.78, 0.17), "\\strut round room", pos="right", gap=0)
    a.caption = "the way of the water"
    sponge(b, needle=True)
    b.circle((M, TOP + 0.05), 0.165, color=tint("ink", 0.2), width=0.8, fill=tint("ink", 0.62))
    b.circle((M - 0.055, TOP + 0.11), 0.035, color=None, fill="white", n=14)
    b.path([(M + 0.5, 1.45), (M + 0.86, 1.68)], color="water", width=1.8, arrow="->")
    b.text((M, 2.4), "\\strut drop of mercury")
    b.text((2.12, 2.0), "\\strut new hole")
    b.caption = "the opening is closed"
