"""G2, Chapter 7, fig:g2-07-opening-plate. The two dishes of the opening, and what they say about a gene."""

import math

from _g2_07 import CODE, RED, card, inch  # noqa: F401
from bhb.figlib import BACK, figure, tint

LAWN = "#EFE6BE"
SHADES = (tint("series1", 0.25), tint("series1", 0.6), tint("series1", 0.88))  # the first, second and third letter
HOLES = ((-0.5, 0.35), (-0.15, 0.55), (0.3, 0.5), (0.62, 0.2), (0.1, 0.2), (-0.3, 0.05), (-0.65, -0.1), (0.4, -0.12), (0.02, -0.2),
         (-0.35, -0.45), (0.12, -0.6), (0.52, -0.45))


def dish(c, x, y, holes):
    c.circle((x, y), 0.96, fill="white", color="muted", width=1.2)
    c.circle((x, y), 0.88, fill=LAWN, color="muted", width=0.8)
    for dx, dy in holes:
        c.circle((x + dx, y + dy), 0.075, fill="white", color="muted", width=0.6)


def strip(c, x, y, added):
    """Five words of three boxes, with a red box added before each box in `added`, read again in threes."""
    row = []
    for k in range(15):
        if k in added:
            row.append(RED)
        row.append(SHADES[k % 3])
    at = [k * 0.108 + (k // 3) * 0.055 for k in range(len(row))]
    left = x - at[-1] / 2
    for dx, fill in zip(at, row, strict=True):
        c.rounded_rect(left + dx - 0.05, y - 0.09, left + dx + 0.05, y + 0.09, 0.012, fill=fill,
                       color="series5" if fill == RED else "ink", width=0.7)


@figure(
    "g2-07-opening-plate",
    size=(5.29, 2.75),
    alt=(
        "Two round dishes with a yellow-grey lawn of bacteria. The left dish is covered by the lawn from edge to edge. The "
        "right dish has twelve clear round holes in its lawn. Below each dish stands a row of small boxes in groups of "
        "three. In the left row two boxes in red have been added, and all groups behind them have shifted. In the right row "
        "three red boxes have been added, and the last groups stand in step again."
    ))
def opening_plate(c):
    inch(c)
    for x, holes, added in ((1.3, (), (2, 5)), (3.95, HOLES, (2, 5, 7))):
        dish(c, x, 1.35, holes)
        strip(c, x, 0.12, added)
