"""C1, Chapter 5, fig:chapter-map. The path of the chapter: one lipid builds a sheet, the sheet takes proteins and
the sheet moves. No scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_05 import CODE, PROTEIN, crooked_arrow, lipid  # noqa: F401

W = 4.75  # about 0.9 of the text block

BW, BH = 5.0, 1.7


def box(c, centre, lines, number=None, accent=False):
    cx, cy = centre
    col = "accent" if accent else "ink"
    c.rounded_rect(cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2, 0.25, color=col, width=1.1)
    dy = 0.42
    shift = 0.7 if len(lines) > 1 and not accent else 0.0      # room for the icon on the left
    for i, line in enumerate(lines):
        y = cy + (len(lines) - 1) * dy / 2 - i * dy
        c.text((cx + shift, y), line, pos="center")
    if number is not None:
        c.text((cx - BW / 2 + 0.27, cy + BH / 2 - 0.32), str(number), pos="center", color="muted")


def icon_lipid(c, at):
    lipid(c, (at[0], at[1] + 0.5), angle=-90, length=1.0, width=0.9, head_r=0.22, tail_len=0.5)


def icon_bag(c, at):
    c.circle(at, 0.55, color="membrane", width=1.4)
    c.circle(at, 0.4, color="membrane", width=0.9)


def icon_sheet(c, at):
    x, y = at
    for yy in (y + 0.18, y - 0.18):
        c.segment((x - 0.55, yy), (x + 0.55, yy), color="membrane", width=1.2)
    c.rounded_rect(x - 0.18, y - 0.34, x + 0.18, y + 0.34, 0.08, color=PROTEIN, width=0.9,
                   fill=tint(PROTEIN, 0.5))


def icon_arrow(c, at):
    crooked_arrow(c, (at[0] - 0.55, at[1] - 0.2), (at[0] + 0.55, at[1] + 0.2), width=1.1, wiggle=0.14)


@figure("c1-05-chapter-map", size=(W, 3.5),
        alt="A path of boxes. A molecule with two ends leads to the sheet that builds itself. From the sheet the path "
            "splits to a mosaic of proteins and to the membrane is a fluid, which join again at the living membrane. "
            "The lab hangs below the last box.")
def chapter_map(c):
    A, B = (7.5, 10.0), (7.5, 7.8)
    Cc, Dd = (3.8, 5.6), (11.2, 5.6)
    E, Lab = (7.5, 3.4), (7.5, 1.2)
    # arrows of the path
    c.arrow((A[0], A[1] - BH / 2), (B[0], B[1] + BH / 2), width=1.0)
    c.arrow((B[0] - 1.2, B[1] - BH / 2), (Cc[0] + 1.0, Cc[1] + BH / 2), width=1.0)
    c.arrow((B[0] + 1.2, B[1] - BH / 2), (Dd[0] - 1.0, Dd[1] + BH / 2), width=1.0)
    c.arrow((Cc[0] + 1.0, Cc[1] - BH / 2), (E[0] - 1.2, E[1] + BH / 2), width=1.0)
    c.arrow((Dd[0] - 1.0, Dd[1] - BH / 2), (E[0] + 1.2, E[1] + BH / 2), width=1.0)
    c.arrow((E[0], E[1] - BH / 2), (Lab[0], Lab[1] + BH / 2), width=1.0)
    # the boxes
    box(c, A, ["A molecule", "with two ends"], number=1)
    box(c, B, ["The sheet that", "builds itself"], number=2)
    box(c, Cc, ["A mosaic", "of proteins"], number=3)
    box(c, Dd, ["The membrane", "is a fluid"], number=4)
    box(c, E, ["The living", "membrane"], accent=True)
    box(c, Lab, ["The lab"], number=5)
    # one icon in each numbered box
    icon_lipid(c, (A[0] - 1.5, A[1]))
    icon_bag(c, (B[0] - 1.5, B[1]))
    icon_sheet(c, (Cc[0] - 1.5, Cc[1]))
    icon_arrow(c, (Dd[0] - 1.5, Dd[1]))
