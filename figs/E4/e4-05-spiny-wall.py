"""E4, Chapter 5, fig:e4-05-spiny-wall. Two hollow bags of the Ruyang rocks, north China. Our own outlines from the sizes in
knoll2006: Shuiyousphaeridium, mean width 148 micrometres, spines 10 to 15 long and 2 to 3 wide that flare at the tip, wall about
1.5 micrometres with a layer of six-sided plates; Tappania, 20 to 160 wide, 0 to 20 outgrowths 25 to 60 long, some branched."""

import math

from _e4_05 import BAG, bar, spiny, uneven, w
from bhb.figlib import figure, tint

W, H = w(1), 2.65


def wall(c, x, y, k):
    """A piece of the wall. k is the length in inches of 1 micrometre."""
    t, n = 1.5 * k, 12 * k
    for px in (x - 0.42, x + 0.36):
        h = 1.25 * k
        c.polygon([(px - 1.7 * h, y), (px - h, y + 0.18 * n), (px - h, y + 0.72 * n), (px - 1.25 * h, y + 0.88 * n), (px - 2.0 * h, y + n),
                   (px + 2.0 * h, y + n), (px + 1.25 * h, y + 0.88 * n), (px + h, y + 0.72 * n), (px + h, y + 0.18 * n), (px + 1.7 * h, y)],
                  fill=tint(BAG, 0.72), color=BAG, width=0.9)
        m = 0.5 * h
        c.polygon([(px - m, y + 0.04 * n), (px - m, y + 0.78 * n), (px - 1.35 * h, y + n), (px + 1.35 * h, y + n), (px + m, y + 0.78 * n),
                   (px + m, y + 0.04 * n)], fill="white", color=BAG, width=0.5)
    c.polygon([(x - 0.82, y - t), (x + 0.80, y - t), (x + 0.80, y), (x - 0.82, y)], fill=tint(BAG, 0.45), color=BAG, width=0.9)
    s = 0.093
    for j in range(3):
        for i in range(12):
            cx, cy = x - 0.82 + s * math.sqrt(3) * (i + 0.5 * (j % 2) + 0.5), y - t - 0.13 - 1.5 * s * j
            if cx + s < x + 0.86:
                c.polygon([(cx + s * math.sin(math.pi / 3 * q), cy + s * math.cos(math.pi / 3 * q)) for q in range(6)],
                          fill=tint(BAG, 0.85), color=BAG, width=0.6)


@figure("e4-05-spiny-wall", size=(W, H), aspect="equal",
        alt="Panel a: a round bag with many short spines evenly spread and a net of small plates. Panel b: a piece of its wall with "
            "two hollow spines that flare at the tip and a row of six-sided plates. Panel c: a bag with seven uneven spines, one forked.")
def spiny_wall(c):
    c.view(0, W, 0, H)
    k = 1.36 / 148
    spiny(c, 0.92, 1.42, 0.68, n=36, long=12.5 * k, wide=1.25 * k * 1.15, net=0.045)
    c.text((0.06, 2.50), r"\textbf{(a)}", pos="right")
    bar(c, 0.92 - 25 * k, 0.36, 50 * k, r"50 \textmu m")
    kb = 0.072
    wall(c, 2.72, 1.42, kb)
    c.text((1.92, 2.50), r"\textbf{(b)}", pos="right")
    c.text((2.72, 0.70), "plates", pos="center")
    bar(c, 2.72 - 2.5 * kb, 0.36, 5 * kb, r"5 \textmu m")
    uneven(c, 4.44, 1.38, 100 * k * 0.92)
    c.text((3.72, 2.50), r"\textbf{(c)}", pos="right")
    bar(c, 4.44 - 25 * k * 0.92, 0.36, 50 * k * 0.92, r"50 \textmu m")
