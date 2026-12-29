"""F6, Chapter 14, fig:f6-14-opening-plate (index.md). A bird in a bag on a spring scale, and the page of a stranger."""

import numpy as np

from _f6_14 import GLASS, STONE, cell, code, penguin, sheet, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
GROUND = 0.42


@figure("f6-14-opening-plate", size=(W, H), aspect="equal",
        alt="On the left an Adélie penguin sits in a cloth bag that hangs from a spring scale on a frame of three "
            "poles. On the right a page shows three cells with the numbers 1, 3 and 4 in brackets, and under the "
            "last one the text 3450.0 g.")
def opening_plate(c):
    c.view(0, W, 0, H)
    shore = sh.spline([(0.02, 1.05), (0.5, 1.22), (0.95, 1.55), (1.35, 1.28), (1.8, 1.40), (2.18, 1.12)], 8)
    c.polygon([(0.02, 0.82), *map(tuple, shore), (2.18, 0.82)], fill=GLASS, color=None)
    land = sh.spline([(0.02, GROUND + 0.02), (0.7, GROUND + 0.07), (1.5, GROUND + 0.05), (2.18, GROUND + 0.02)], 8)
    c.polygon([(0.02, GROUND - 0.12), *map(tuple, land), (2.18, GROUND - 0.12)], fill=tint("ink", 0.82), color=None)
    # the frame of three poles
    top = (1.10, 3.12)
    for foot in ((0.16, GROUND + 0.03), (2.04, GROUND + 0.03), (1.50, GROUND + 0.06)):
        c.segment(foot, (top[0] + 0.05 * (top[0] - foot[0]), top[1] + 0.13), color="ink", width=2.6)
        c.segment(foot, (top[0] + 0.05 * (top[0] - foot[0]), top[1] + 0.13), color=STONE, width=1.4)
    c.segment((1.02, 3.10), (1.18, 3.10), color="ink", width=2.4)
    # the spring scale
    c.segment((1.10, 3.08), (1.10, 2.90), color="ink", width=1.2)
    c.rounded_rect(1.02, 2.30, 1.18, 2.92, 0.05, fill="white", color="ink", width=1.0)
    for i in range(9):
        v = 2.84 - 0.055 * i
        c.segment((1.04, v), (1.11 if i % 2 == 0 else 1.08, v), color="ink", width=0.7)
    c.segment((1.03, 2.60), (1.17, 2.60), color="ink", width=2.2)
    c.segment((1.10, 2.30), (1.10, 2.18), color="ink", width=1.2)
    # the bird in the bag
    hook = (1.10, 2.18)
    penguin(c, "Adelie", 1.09, 1.12, 0.86, k=1.0)
    bag = sh.spline([(0.80, 1.62), (0.74, 1.30), (0.80, 1.00), (1.08, 0.88), (1.36, 0.98), (1.43, 1.30), (1.38, 1.62)], 9)
    rim = sh.spline([(1.38, 1.62), (1.24, 1.585), (1.08, 1.575), (0.94, 1.585), (0.80, 1.62)], 7)
    c.polygon(np.concatenate([bag, rim[1:-1]]), fill=tint("rna", 0.72), color="ink", width=1.0)
    for line in ([(0.92, 1.50), (0.88, 1.28), (0.95, 1.06)], [(1.26, 1.50), (1.31, 1.26), (1.24, 1.05)], [(1.09, 1.48), (1.07, 1.30), (1.10, 1.16)]):
        c.path(sh.spline(line, 7), color="light", width=0.8)
    c.path([(0.80, 1.62), hook, (1.38, 1.62)], color="ink", width=1.0)
    # the page
    sheet(c, 2.36, 0.34, 2.86, 2.86)
    v = cell(c, 2.42, 2.94, 2.66, 1, ["mass = np.array(", "~~~~[3900, 3950, 3400])"])
    v = cell(c, 2.42, v - 0.22, 2.66, 3, ["mass = mass - 150"])
    cell(c, 2.42, v - 0.22, 2.66, 4, ['print(mass.mean(), "g")'], out="3450.0 g")
