"""C1, Chapter 4, fig:chapter-map. The road through the chapter: boxes, arrows and the section numbers. No scale."""

import numpy as np

from _c1_kit import Part, inches
from _c1_04 import NUCLEIC, SMALL, STORE, WATER

from bhb.figlib import WIDE, figure, tint

CODE = "C1"

BW, BH = 2.06, 0.36      # the width and height of a box, inches


def box(c, cx, cy, title, colour, num=None):
    """A rounded box with its title, and its section number in a small disc on the upper left when given."""
    x0, y0, x1, y1 = cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2
    c.rounded_rect(x0, y0, x1, y1, 0.08, fill=tint(colour, 0.82), color="ink", width=0.7)
    c.text((cx + 0.2, cy), title, pos="center", color="ink")
    if num is not None:
        c.circle((x0 + 0.01, y1 - 0.02), 0.115, fill="accent", color="accent", width=0.7)
        c.label((x0 + 0.01, y1 - 0.02), str(num), pos="center", color="white", size="footnotesize")


# A small icon in the left of each box: a drop, bars, a chain, two ions, a count, a crowd, a flask.
def icon_drop(c, x, y, col):
    c.spline([(x, y + 0.75), (x + 0.42, y + 0.0), (x + 0.3, y - 0.5), (x, y - 0.65), (x - 0.3, y - 0.5), (x - 0.42, y)],
             closed=True, fill=tint(col, 0.4), color=col, width=0.6)


def icon_bars(c, x, y, col):
    for i, h in enumerate((0.6, 1.1, 0.85)):
        bx = x - 0.7 + i * 0.5
        c.polygon([(bx, y - 0.55), (bx + 0.35, y - 0.55), (bx + 0.35, y - 0.55 + h), (bx, y - 0.55 + h)],
                  fill=tint(col, 0.5), color="ink", width=0.5)


def icon_chain(c, x, y, col):
    for i in range(3):
        c.circle((x - 0.55 + i * 0.6, y), 0.33, fill=tint(col, 0.5), color="ink", width=0.5)


def icon_ions(c, x, y, col):
    for dx, words in ((-0.4, "+"), (0.55, "-")):
        c.circle((x + dx, y), 0.42, fill=tint(col, 0.55), color="ink", width=0.5)
        c.segment((x + dx - 0.2, y), (x + dx + 0.2, y), color="ink", width=0.8)
        if words == "+":
            c.segment((x + dx, y - 0.2), (x + dx, y + 0.2), color="ink", width=0.8)


def icon_count(c, x, y, col):
    c.label((x, y), "1,2,3", pos="center", color=col, math=False, size="footnotesize")


def icon_crowd(c, x, y, col):
    for a, b in ((-0.6, 0.35), (0, 0.45), (0.6, 0.3), (-0.75, -0.2), (-0.2, -0.1), (0.35, -0.2), (-0.45, -0.6), (0.1, -0.6),
                 (0.65, -0.55)):
        c.circle((x + a, y + b), 0.24, fill=tint("protein", 0.6), color="ink", width=0.4)


def icon_flask(c, x, y, col):
    c.polygon([(x - 0.2, y + 0.7), (x - 0.2, y + 0.1), (x - 0.6, y - 0.6), (x + 0.6, y - 0.6), (x + 0.2, y + 0.1),
               (x + 0.2, y + 0.7)], fill=tint(col, 0.5), color="ink", width=0.5)


@figure("c1-04-chapter-map", size=(4.7, 3.55), alt="A map of the chapter as boxes joined by arrows. From the top: Mostly water, section one. Then The dry "
            "mass, which splits into two boxes, The big molecules, section two, and The small ions, section three. "
            "The two join at Counting the molecules, section four. Then The crowded cell, section five. A box for the "
            "lab, section six, hangs below. Each box carries a small icon.")
def chapter_map(c):
    inches(c, 4.7, 3.55)
    mid, left, right = 2.29, 1.2, 3.38
    y1, yd, ysplit, y4, y5, ylab = (3.14 - 0.585 * i for i in range(6))
    for p, q in (((mid, y1), (mid, yd)), ((1.73, yd), (1.73, ysplit)), ((2.85, yd), (2.85, ysplit)),
                 ((1.73, ysplit), (1.73, y4)), ((2.85, ysplit), (2.85, y4)), ((mid, y4), (mid, y5))):
        c.arrow((p[0], p[1] - BH / 2), (q[0], q[1] + BH / 2), color="mutedtext", width=0.8)
    c.path([(mid, y5 - BH / 2), (mid, ylab + BH / 2)], color="mutedtext", width=0.8, dash="dashed", arrow="->")
    for x, y, title, colour, icon, num in (
        (mid, y1, r"\text{Mostly water}", WATER, icon_drop, 1), (mid, yd, r"\text{The dry mass}", STORE, icon_bars, None),
        (left, ysplit, r"\text{The big molecules}", NUCLEIC, icon_chain, 2),
        (right, ysplit, r"\text{The small ions}", SMALL, icon_ions, 3),
        (mid, y4, r"\text{Counting the molecules}", NUCLEIC, icon_count, 4),
        (mid, y5, r"\text{The crowded cell}", WATER, icon_crowd, 5),
        (mid, ylab, r"\text{Lab: dry a vegetable}", STORE, icon_flask, 6)):
        box(c, x, y, title, colour, num)
        icon(Part(c, (x - BW / 2 + 0.29, y), 0.2), 0, 0, colour)
