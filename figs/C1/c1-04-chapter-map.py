"""C1, Chapter 4, fig:chapter-map. The road through the chapter: boxes, arrows and the section numbers. No scale."""

import numpy as np

from _c1_04 import NUCLEIC, SMALL, STORE, WATER

from bhb.figlib import WIDE, figure, tint

CODE = "C1"

BW, BH = 9.5, 3.0      # the width and height of a box


def box(c, cx, cy, title, colour, num=None):
    """A rounded box with its title, and its section number in a small disc on the upper left when given."""
    x0, y0, x1, y1 = cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2
    c.rounded_rect(x0, y0, x1, y1, 0.7, fill=tint(colour, 0.82), color="ink", width=0.7)
    c.text((cx + 1.1, cy), title, pos="center", color="ink")
    if num is not None:
        c.circle((x0 + 0.1, y1 - 0.1), 0.95, fill=tint("accent", 0.3), color="accent", width=0.7)
        c.label((x0 + 0.1, y1 - 0.1), str(num), pos="center", color="white")


def arrow(c, p, q):
    c.path([p, q], color="mutedtext", width=0.8, arrow="->")


@figure("c1-04-chapter-map", size=(WIDE, 3.4), aspect="auto",
        alt="A map of the chapter as boxes joined by arrows. From the top: Mostly water, section one. Then The dry "
            "mass, which splits into two boxes, The big molecules, section two, and The small ions, section three. "
            "The two join at Counting the molecules, section four. Then The crowded cell, section five. A box for the "
            "lab, section six, hangs below. Each box carries a small icon.")
def chapter_map(c):
    mid = 0.0
    y1, yd, ysplit, y4, y5, ylab = 20.0, 15.5, 10.5, 5.5, 1.0, -4.0
    left, right = -8.0, 8.0

    box(c, mid, y1, r"\text{Mostly water}", WATER, 1)
    box(c, mid, yd, r"\text{The dry mass}", STORE)
    box(c, left, ysplit, r"\text{The big molecules}", NUCLEIC, 2)
    box(c, right, ysplit, r"\text{The small ions}", SMALL, 3)
    box(c, mid, y4, r"\text{Counting the molecules}", NUCLEIC, 4)
    box(c, mid, y5, r"\text{The crowded cell}", WATER, 5)
    box(c, mid, ylab, r"\text{Lab: dry a vegetable}", STORE, 6)

    arrow(c, (mid, y1 - BH / 2), (mid, yd + BH / 2))
    arrow(c, (left, yd - BH / 2), (left, ysplit + BH / 2))
    arrow(c, (right, yd - BH / 2), (right, ysplit + BH / 2))
    c.segment((mid, yd - BH / 2), (mid, (yd + ysplit) / 2), color="mutedtext", width=0.8)
    c.segment((left, (yd + ysplit) / 2), (right, (yd + ysplit) / 2), color="mutedtext", width=0.8)
    arrow(c, (left, ysplit - BH / 2), (left, (ysplit + y4) / 2))
    arrow(c, (right, ysplit - BH / 2), (right, (ysplit + y4) / 2))
    c.segment((left, (ysplit + y4) / 2), (right, (ysplit + y4) / 2), color="mutedtext", width=0.8)
    c.segment((mid, (ysplit + y4) / 2), (mid, y4 + BH / 2), color="mutedtext", width=0.8)
    arrow(c, (mid, y4 - BH / 2), (mid, y5 + BH / 2))
    c.path([(mid, y5 - BH / 2), (mid, ylab + BH / 2)], color="mutedtext", width=0.8, dash="dashed", arrow="->")

    # A small icon in the left of each box: a drop, bars, a chain, two ions, a count, a crowd, a flask.
    icon_drop(c, left_of(mid), y1, WATER)
    icon_bars(c, left_of(mid), yd, STORE)
    icon_chain(c, left_of(left), ysplit, NUCLEIC)
    icon_ions(c, left_of(right), ysplit, SMALL)
    icon_count(c, left_of(mid), y4, NUCLEIC)
    icon_crowd(c, left_of(mid), y5, WATER)
    icon_flask(c, left_of(mid), ylab, STORE)


def left_of(cx):
    return cx - BW / 2 + 1.2


def icon_drop(c, x, y, col):
    c.circle((x, y - 0.15), 0.5, fill=tint(col, 0.4), color=col, width=0.6)
    c.polygon([(x, y + 0.75), (x - 0.4, y + 0.1), (x + 0.4, y + 0.1)], fill=tint(col, 0.4), color=col, width=0.6)


def icon_bars(c, x, y, col):
    for i, h in enumerate((0.5, 0.9, 0.7)):
        bx = x - 0.5 + i * 0.5
        c.polygon([(bx, y - 0.5), (bx + 0.35, y - 0.5), (bx + 0.35, y - 0.5 + h), (bx, y - 0.5 + h)],
                  fill=tint(col, 0.5), color="ink", width=0.5)


def icon_chain(c, x, y, col):
    for i in range(3):
        c.circle((x - 0.6 + i * 0.6, y), 0.33, fill=tint(col, 0.5), color="ink", width=0.5)


def icon_ions(c, x, y, col):
    c.circle((x - 0.45, y + 0.15), 0.4, fill=tint(col, 0.45), color="ink", width=0.5)
    c.label((x - 0.45, y + 0.15), "+", pos="center", color="ink")
    c.circle((x + 0.45, y - 0.15), 0.32, fill=tint(col, 0.6), color="ink", width=0.5)
    c.label((x + 0.45, y - 0.15), r"-", pos="center", color="ink")


def icon_count(c, x, y, col):
    c.text((x, y), r"1,2,3", pos="center", color=col)


def icon_crowd(c, x, y, col):
    rs = np.random.default_rng(5)
    for _ in range(9):
        p = rs.uniform(-0.7, 0.7, 2)
        c.circle((x + p[0], y + p[1]), 0.26, fill=tint("protein", 0.6), color="ink", width=0.4)


def icon_flask(c, x, y, col):
    c.polygon([(x - 0.2, y + 0.6), (x - 0.2, y + 0.1), (x - 0.6, y - 0.6), (x + 0.6, y - 0.6), (x + 0.2, y + 0.1),
               (x + 0.2, y + 0.6)], fill=tint(col, 0.5), color="ink", width=0.5)
