"""C1, Chapter 13, fig:division-across-life. The same two steps, copy and part, at four scales of life: a bacterium, a
budding yeast, an animal cell, and a whole body as a tree of divisions. The parts change (a DNA ring or many
chromosomes; a pinch, a bud or a wall; a spindle or none) but the plan is one. A drawing of our own, schematic, not to
scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_13 import CELL, CHROMO, ENVELOPE, NUCLEUS, WALL, chromatid, nucleus, polar, stage


CODE = "C1"


@figure("c1-13-division-across-life", size=(5.35, 1.95),
        alt="Four stops on a line from left to right. First, a bacterium: a ring of DNA copied, the two rings"
            " moved to the ends, the cell pinched in two. Second, a yeast cell with a small bud, its nucleus"
            " stretched into the bud. Third, an animal cell dividing with a full spindle, as in this chapter."
            " Fourth, a body shown as a tree of divisions from one cell at the root to many cells at the crown,"
            " with arrows at a skin wound and in the bone marrow.")
def division_across_life(c):
    inches(c, 5.35, 1.95)
    y = 0.9
    # A bacterium: two copies of one ring of DNA at the ends, the cell pinched in the middle.
    x = 0.6
    pts = shape.capsule(1.05, 0.46, 160)
    pts = pts * np.stack([np.ones(len(pts)), 1 - 0.45 * np.exp(-(pts[:, 0] / 0.07) ** 2)], axis=1)
    c.polygon(pts + (x, y), fill=CELL, color=WALL, width=1.6)
    for s in (-1, 1):
        rs = shape.rng("ring of DNA")
        c.polygon(shape.place(shape.blob(0.125, 0.11, rough=0.22, rs=rs, modes=(3, 6)), (x + s * 0.27, y)), color=CHROMO, width=1.3, fill=None)
    # A budding yeast: the nucleus stretches into the bud. Scars of earlier buds on the far side.
    x = 1.72
    body = shape.union([shape.place(shape.blob(0.34, 0.31, rough=0), (x, y)), shape.place(shape.blob(0.19, 0.18, rough=0), (x + 0.33, y + 0.3))], 0.01, blend=1.5, n=140)
    c.polygon(body, fill=CELL, color="ink", width=1.4)
    ends = [(x + 0.02, y + 0.02), (x + 0.2, y + 0.18), (x + 0.36, y + 0.32)]
    c.polygon(shape.tube(shape.resample(shape.spline(np.array(ends)), n=30), 0.09 + 0.13 * np.abs(np.linspace(-1, 1, 30)) ** 1.5), fill=NUCLEUS, color=ENVELOPE, width=1.0)
    for p in (ends[0], ends[2]):
        for s in (-1, 1):
            chromatid(c, [(p[0] + s * 0.03, p[1] - 0.05), (p[0] + s * 0.035, p[1]), (p[0] + s * 0.03, p[1] + 0.05)], 0.025, CHROMO)
    for a in (195, 235):
        p = polar((x, y), 0.265, a)
        c.polygon(shape.place(shape.blob(0.07, 0.022, rough=0), p, a + 90), fill=tint("ink", 0.7), color="ink", width=0.6)
    # An animal cell with its spindle.
    stage(c, (2.92, y), 0.46, "meta")
    # A body: a tree of divisions, the first cell at the foot.
    x0, x1, top, foot = 3.75, 5.1, 1.24, 0.42
    leaves = np.linspace(x0, x1, 8)
    rows = [leaves]
    while len(rows[-1]) > 1:
        rows.append((rows[-1][::2] + rows[-1][1::2]) / 2)
    ys = np.linspace(top, foot, len(rows))
    for k in range(1, len(rows)):
        for i, u in enumerate(rows[k]):
            for v in rows[k - 1][2 * i:2 * i + 2]:
                c.segment((u, ys[k]), (v, ys[k - 1]), color="ink", width=0.9)
    for row, v in zip(rows, ys):
        for u in row:
            c.circle((u, v), 0.055, fill=tint("ink", 0.8), color="ink", width=0.8)
    c.arrow((leaves[1], 1.5), (leaves[1], top + 0.08), color="accent")
    c.arrow((leaves[6], 1.5), (leaves[6], top + 0.08), color="accent")
    lines(c, (leaves[1], 1.5), r"skin\\wound", pos="above", color="accent", gap=1)
    lines(c, (leaves[6], 1.5), r"bone\\marrow", pos="above", color="accent", gap=1)
    for x, words in ((0.6, "bacterium"), (1.72, "yeast"), (2.92, "animal cell"), (4.43, "a whole body")):
        c.text((x, 0.13), words, pos="center")
