"""L1, Chapter 11, fig:l1-11-summary (summary.md). Three paths of influence with their signs, the arch of the keystone, and
a willow by a stream. A dashed arrow with a sign is an influence, as in the whole volume."""

from _l1_11 import CODE, SEA, arch, bee, dam, dragonfly, fence, fish, flower, hopper, kelp, lines, midge, orca, otter, rect, rice, say, sea, sign, spider, urchin, w, willow  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
XS = (0.42, 1.50, 2.58, 3.66)
ROWS = (3.02, 2.24, 1.46)


def small_flower(c, x, y):
    c.segment((x, y - 0.24), (x, y + 0.05), color="plastid", width=1.4)
    for m in (-1, 1):
        c.segment((x, y - 0.14), (x + 0.09 * m, y - 0.06), color="plastid", width=1.4)
    flower(c, x, y + 0.08, 0.14, turn=18, width=0.6)


PATHS = [
    ([lambda c, x, y: midge(c, x, y + 0.02, 0.44), lambda c, x, y: spider(c, x, y, 0.42, angle=60), lambda c, x, y: hopper(c, x, y, 0.42), lambda c, x, y: rice(c, x, y - 0.25, 0.50, stems=5)],
     ("midge", "spider", "planthopper", "rice"), (1, 0, 0), 1),
    ([lambda c, x, y: fish(c, x, y, 0.50), lambda c, x, y: dragonfly(c, x + 0.08, y, 0.42, angle=200), lambda c, x, y: bee(c, x, y - 0.04, 0.38), small_flower],
     ("fish", "dragonfly", "bee", "flower"), (0, 0, 1), 1),
    ([lambda c, x, y: orca(c, x, y - 0.02, 0.62), lambda c, x, y: otter(c, x + 0.03, y, 0.52, prey=False), lambda c, x, y: urchin(c, x, y, 0.17), lambda c, x, y: kelp(c, x, y - 0.20, 0.46, key=1, pairs=6)],
     ("killer whale", "otter", "urchin", "kelp"), (0, 0, 0), 0),
]


@figure("l1-11-summary", size=(W, H), aspect="equal",
        alt="Three rows of small drawings with signs between them. Rice field: midge plus spider minus planthopper minus rice; whole path plus. Pond: fish minus dragonfly minus bee plus"
            " flower; whole path plus. Sea: killer whale minus otter minus urchin minus kelp; whole path minus. Below, an arch with a dark keystone, and a willow with a fence and water.")
def summary(c):
    c.view(0, W, 0, H)
    say(c, 4.78, 3.42, "whole path", color="mutedtext")
    for y, (icons, names, signs, whole) in zip(ROWS, PATHS, strict=True):
        for x, icon, name in zip(XS, icons, names, strict=True):
            icon(c, x, y)
            say(c, x, y - 0.36, name)
        for x, s in zip(XS, signs, strict=False):
            c.segment((x + 0.38, y), (x + 0.72, y), color="accent", width=1.1, dash="dashed", arrow="->")
            sign(c, x + 0.53, y + 0.15, s)
        sign(c, 4.78, y, whole, r=0.15)
    c.segment((0.05, 0.93), (W - 0.05, 0.93), color="muted", width=0.6)
    arch(c, 0.48, 0.27, 0.42, stones=4)
    lines(c, 1.02, 0.55, ["small share,", "large effect"], pos="right")
    g = 0.16
    rect(c, 2.66, g, 3.00, g + 0.14, fill=SEA, color=None)
    sea(c, 2.66, 3.00, g + 0.14, high=0.012, waves=2)
    dam(c, 3.03, g, 0.17)
    c.segment((2.64, g), (3.72, g), color="membrane", width=1.4)
    willow(c, 3.40, g + 0.02, 0.66, key=3, stems=5, width=1.0)
    fence(c, 3.18, 3.66, g + 0.02, 0.32, posts=4)
    lines(c, 3.84, 0.63, ["putting back is", "not playing", "backwards"], pos="right")
