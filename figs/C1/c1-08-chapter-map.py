"""C1, Chapter 8, fig:chapter-map. The road through the chapter as boxes and arrows, with the section numbers. The
export route is one line of four stops with a fork near the end to the lysosome; the lab, the scales section and the
wrong ideas hang below. No scale."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_08 import CARGO, ER, GOLGI, GRAIN, RIBO, TAG, clock, grain, tag_flag

CODE = "C1"

BW, BH = 16.0, 10.5     # the width and height of a box


def box(c, cx, cy, lines, colour, num):
    """A rounded box with its short title in the middle, its number in a disc on the top-left corner (half outside),
    and room for an icon in the lower part."""
    x0, y0, x1, y1 = cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2
    c.rounded_rect(x0, y0, x1, y1, 1.2, fill=tint(colour, 0.84), color="ink", width=0.7)
    if len(lines) == 1:
        c.text((cx, cy + 1.0), lines[0], pos="center")
    else:
        c.text((cx, cy + 1.7), lines[0], pos="center")
        c.text((cx, cy + 0.0), lines[1], pos="center")
    c.circle((x0 + 0.4, y1 + 0.4), 1.4, fill=tint("accent", 0.4), color="accent", width=0.7)
    c.label((x0 + 0.4, y1 + 0.4), str(num), pos="center", color="white")
    return (x0, y0, x1, y1)


def arrow(c, p, q, dash="solid"):
    c.path([p, q], color="ink", width=0.9, arrow="->", dash=dash)


@figure("c1-08-chapter-map", size=(WIDE, 2.9),
        alt="A path with five stops along a cell. First a protein made for export, then folding and a quality check, "
            "then the journey to the Golgi with a clock, then packing into a grain and release, and last a fork where "
            "a tagged enzyme turns off towards the lysosome. The lab hangs below the last stop.")
def chapter_map(c):
    top, bot = 20.0, 2.0
    xs = [-30, -10, 10, 30]
    titles = [("Made for", "export"), ("Folding and", "checking"),
              ("The journey", "and the clock"), ("Packing", "and release")]
    cols = [RIBO, ER, GOLGI, GRAIN]
    boxes = [box(c, xs[i], top, titles[i], cols[i], i + 1) for i in range(4)]
    for i in range(3):
        arrow(c, (boxes[i][2], top), (boxes[i + 1][0], top))

    # the fork: the default road runs out of the cell; a tagged road turns off to the lysosome
    arrow(c, (boxes[3][2], top), (boxes[3][2] + 7, top))
    c.text((boxes[3][2] + 7.6, top), "out", pos="right")
    b5 = box(c, 30, bot, ("A tag for", "the lysosome"), TAG, 5)
    arrow(c, (30, boxes[3][1]), (30, b5[3]), dash="dashed")

    # the satellites below
    box(c, -30, bot, ("Find an", "address"), ER, 6)
    box(c, -10, bot, ("Across", "scales"), GOLGI, 7)
    box(c, 10, bot, ("Wrong", "ideas"), CARGO, 8)

    icon_export(c, xs[0], top - 3.2)
    icon_fold(c, xs[1], top - 3.2)
    clock(c, (xs[2], top - 3.4), 1.6)
    grain(c, (xs[3], top - 3.2), 1.6, core=True)
    tag_flag(c, (30 - 2.0, bot - 3.6), (30 - 2.0, bot - 1.6))
    icon_lens(c, -30, bot - 3.2)
    icon_scales(c, -10, bot - 3.2)
    icon_warn(c, 10, bot - 3.2)


def icon_export(c, x, y):
    c.circle((x - 0.9, y), 1.2, fill=tint(RIBO, 0.4), color=RIBO, width=0.6)
    c.arrow((x + 0.1, y), (x + 1.4, y), color="ink", width=0.9)


def icon_fold(c, x, y):
    s = np.linspace(0, 1, 30)
    pts = np.stack([x - 1.6 + 3.2 * s, y + 1.0 * np.sin(3 * np.pi * s)], axis=1)
    c.polyline(pts, color=ER, width=1.0)


def icon_lens(c, x, y):
    c.circle((x - 0.4, y + 0.4), 1.1, color="ink", width=0.9)
    c.segment((x + 0.4, y - 0.4), (x + 1.5, y - 1.5), color="ink", width=1.2)


def icon_scales(c, x, y):
    for r in (1.6, 1.0, 0.5):
        c.rounded_rect(x - r, y - r, x + r, y + r, 0.2, color=GOLGI, width=0.7)


def icon_warn(c, x, y):
    c.polygon([(x, y + 1.5), (x - 1.4, y - 1.1), (x + 1.4, y - 1.1)], fill=tint(CARGO, 0.3), color=CARGO, width=0.8)
    c.label((x, y - 0.2), "!", pos="center", color=CARGO)
