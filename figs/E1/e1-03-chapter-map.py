"""E1, Chapter 3, fig:e1-03-chapter-map. Six kinds of evidence, one icon each, with arrows that lead to one answer.
The number at each box is the section of the chapter."""

import math

from _e1_03 import HAND, RADIUS, ULNA, UPPER, bone, chain, w
from bhb.figlib import figure, tint

W, H = w(0.9), 3.0
BW, BH = 1.36, 1.02


def groups(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.27, x + 0.42, y + 0.27, 0.06, color="ink", width=0.8, fill="white")
    c.rounded_rect(x - 0.12, y - 0.20, x + 0.36, y + 0.20, 0.05, color="series1", width=0.9, fill=tint("series1", 0.85))
    c.rounded_rect(x + 0.04, y - 0.12, x + 0.29, y + 0.12, 0.04, color="series1", width=0.9, fill=tint("series1", 0.6))


def bones(c, x, y):
    bone(c, (x - 0.44, y), (x - 0.14, y + 0.02), 0.06, 0.04, UPPER)
    bone(c, (x - 0.12, y + 0.05), (x + 0.12, y + 0.07), 0.035, 0.025, RADIUS)
    bone(c, (x - 0.12, y - 0.04), (x + 0.12, y - 0.05), 0.035, 0.025, ULNA)
    for k, a in enumerate((125, 108, 90, 72, 55)):
        chain(c, (x + 0.16, y + 0.10 - 0.05 * k), a, [0.13, 0.08], 0.02, HAND, gap=0.01)


def fossil(c, x, y):
    for k in range(4):
        c.segment((x - 0.44, y - 0.27 + 0.18 * k), (x + 0.44, y - 0.27 + 0.18 * k), color="muted", width=0.7)
    c.polygon([(x - 0.44, y - 0.09), (x + 0.44, y - 0.09), (x + 0.44, y + 0.09), (x - 0.44, y + 0.09)],
              fill=tint("series2", 0.75), color=None, width=0)
    c.spline([(x - 0.28, y), (x - 0.12, y + 0.055), (x + 0.10, y + 0.035), (x + 0.30, y), (x + 0.10, y - 0.035),
              (x - 0.12, y - 0.055)], color="series2", width=0.9, closed=True, fill="white")


def island(c, x, y):
    c.path([(x - 0.46 + 0.023 * k, y - 0.16 + 0.018 * math.sin(k * 0.8)) for k in range(41)], color="series1", width=1.0)
    c.spline([(x - 0.27, y - 0.12), (x - 0.12, y + 0.06), (x, y + 0.24), (x + 0.10, y + 0.10), (x + 0.28, y - 0.12)],
             color="series3", width=1.0, closed=True, fill=tint("series3", 0.7))


def fused(c, x, y):
    for (a, b), col, yy in (((-0.42, -0.02), "series1", 0.15), ((0.02, 0.42), "series5", 0.15)):
        c.rounded_rect(x + a, y + yy - 0.055, x + b, y + yy + 0.055, 0.05, color=col, width=0.8, fill=tint(col, 0.5))
    c.arrow((x, y + 0.06), (x, y - 0.07), color="ink", width=0.8)
    c.rounded_rect(x - 0.42, y - 0.205, x + 0.01, y - 0.095, 0.05, color="series1", width=0.8, fill=tint("series1", 0.5))
    c.rounded_rect(x - 0.01, y - 0.205, x + 0.42, y - 0.095, 0.05, color="series5", width=0.8, fill=tint("series5", 0.5))


def broken(c, x, y):
    for yy in (0.12, -0.12):
        c.segment((x - 0.44, y + yy), (x + 0.44, y + yy), color="muted", width=0.8)
        for k in range(5):
            a = x - 0.42 + 0.18 * k
            hit = k == 3
            c.polygon([(a, y + yy - 0.06), (a + 0.12, y + yy - 0.06), (a + 0.12, y + yy + 0.06), (a, y + yy + 0.06)],
                      fill="white" if hit else tint("series4", 0.5), color="series4", width=0.8)
            if hit:
                c.segment((a, y + yy - 0.06), (a + 0.12, y + yy + 0.06), color="ink", width=1.0)
                c.segment((a, y + yy + 0.06), (a + 0.12, y + yy - 0.06), color="ink", width=1.0)


@figure("e1-03-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six boxes around a box in the middle that reads shared ancestors, section 7. Each box has a number and "
            "a small picture. One: groups inside groups, with boxes in boxes. Two: one plan of bones, with an arm. Three: "
            "a fossil in the right rock, with a fish between layers. Four: life on islands. Five: two chromosomes into one. "
            "Six: broken in the same place, with two rows of blocks that have the same block crossed out. An arrow leads "
            "from each box to the middle.")
def chapter_map(c):
    c.view(0, W, 0, H)
    mx, my = W / 2, H / 2
    items = [(BW / 2 + 0.02, H - BH / 2 - 0.02, "1  groups", groups), (mx, H - BH / 2 - 0.02, "2  bones", bones),
             (W - BW / 2 - 0.02, H - BH / 2 - 0.02, "3  fossils", fossil), (BW / 2 + 0.02, BH / 2 + 0.02, "4  islands", island),
             (mx, BH / 2 + 0.02, "5  chromosomes", fused), (W - BW / 2 - 0.02, BH / 2 + 0.02, "6  broken genes", broken)]
    c.rounded_rect(mx - 1.02, my - 0.19, mx + 1.02, my + 0.19, 0.10, color="ink", width=1.3, fill=tint("muted", 0.85))
    c.text((mx, my), "7  shared ancestors", pos="center")
    for x, y, name, icon in items:
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
        icon(c, x, y + 0.13)
        c.text((x, y - 0.36), name, pos="center")
        s = 1 if y > my else -1
        dx = 0 if x == mx else (0.62 if x < mx else -0.62)
        c.arrow((x + (0 if dx == 0 else dx * 0.75), y - s * (BH / 2 + 0.02)),
                (mx + (0 if dx == 0 else (-0.80 if x < mx else 0.80)), my + s * 0.21), color="ink", width=1.0)
