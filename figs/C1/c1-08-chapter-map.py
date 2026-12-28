"""C1, Chapter 8, fig:chapter-map. The road through the chapter as boxes and arrows, with the section numbers. The
export route is one line of four stops with a fork near the end to the lysosome; the lab, the scales section and the
wrong ideas hang below. No scale."""

import numpy as np

from _c1_kit import inches, lines, roadmap
from bhb.figlib import figure, tint
from _c1_08 import grain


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


@figure("c1-08-chapter-map", size=(4.7, 2.3),
        alt="A path with five stops along a cell. First a protein made for export, then folding and a quality check, "
            "then the journey to the Golgi with a clock, then packing into a grain and release, and last a fork where "
            "a tagged enzyme turns off towards the lysosome. The lab hangs below the last stop.")
def chapter_map(c):
    inches(c, 4.7, 2.3)
    boxes = {1: (0.5, 1.78, 0.96, r"made for\\export", 1), 2: (1.7, 1.78, 0.96, r"folding and\\checking", 2),
             3: (2.9, 1.78, 0.96, r"the journey,\\the clock", 3), 4: (4.08, 1.78, 0.96, r"packing and\\release", 4),
             5: (4.08, 0.9, 0.96, r"a tag for the\\lysosome", 5), 6: (4.08, 0.25, 0.96, r"the lab", 6),
             7: (2.4, 0.25, 1.1, r"across scales", 7), 8: (0.9, 0.25, 1.1, r"wrong ideas", 8)}
    roadmap(c, boxes, [(1, 2), (2, 3), (3, 4), (4, 5, "dashed")], main=4)
