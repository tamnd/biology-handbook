"""C1, Chapter 13, fig:division-across-life. The same two steps, copy and part, at four scales of life: a bacterium, a
budding yeast, an animal cell, and a whole body as a tree of divisions. The parts change (a DNA ring or many
chromosomes; a pinch, a bud or a wall; a spindle or none) but the plan is one. A drawing of our own, schematic, not to
scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CHROMO, CYTO, ENVELOPE, FOLLOW, WALL, chromo_x, fibre, pole

CODE = "C1"

XS = (1.6, 4.4, 7.2, 10.4)


def bacterium(c, x):
    c.rounded_rect(x - 1.0, -0.45, x + 1.0, 0.45, 0.45, color=WALL, width=1.6, fill=tint(CYTO, 0.85))
    for dx in (-0.5, 0.5):
        c.circle((x + dx, 0), 0.2, color=CHROMO, width=1.6, fill=None)
    # the pinch in the middle
    c.segment((x, 0.45), (x, 0.2), color="ink", width=1.0)
    c.segment((x, -0.45), (x, -0.2), color="ink", width=1.0)


def yeast(c, x):
    c.circle((x - 0.1, 0), 0.6, color="ink", width=1.4, fill=tint(CYTO, 0.85))
    c.circle((x + 0.6, 0.35), 0.32, color="ink", width=1.4, fill=tint(CYTO, 0.85))   # the bud
    c.circle((x - 0.1, 0), 0.2, color=ENVELOPE, width=1.1, fill=tint(ENVELOPE, 0.8))  # the nucleus
    c.arrow((x + 0.15, 0.12), (x + 0.45, 0.3), color=ENVELOPE, width=0.9)
    for a in (200, 225, 250):   # the bud scar
        c.segment((x - 0.1 + 0.6 * np.cos(np.radians(a)), 0.6 * np.sin(np.radians(a))),
                  (x - 0.1 + 0.72 * np.cos(np.radians(a)), 0.72 * np.sin(np.radians(a))), color=WALL, width=0.8)


def animal(c, x):
    c.circle((x, 0), 0.7, color="ink", width=1.4, fill=tint(CYTO, 0.85))
    pole(c, (x - 0.58, 0), reach=0.2)
    pole(c, (x + 0.58, 0), reach=0.2)
    for dy in (0.3, 0.0, -0.3):
        chromo_x(c, (x, dy), h=0.11, spread=0.06, width=1.8)
        fibre(c, (x - 0.58, 0), (x - 0.08, dy))
        fibre(c, (x + 0.58, 0), (x + 0.08, dy))


def body(c, x):
    # a tree of divisions, from one cell at the root to many at the crown
    levels = [[(x, -0.9)]]
    for d in range(3):
        nxt = []
        for (px, py) in levels[-1]:
            for s in (-1, 1):
                q = (px + s * 0.55 / (d + 1), py + 0.6)
                c.segment((px, py), q, color="ink", width=0.9)
                nxt.append(q)
        levels.append(nxt)
    for (lx, ly) in levels[-1]:
        c.circle((lx, ly), 0.07, color="ink", width=0.7, fill=tint("ink", 0.7))
    crown = levels[-1]
    c.arrow((x - 1.6, 0.9), (crown[0][0] - 0.05, crown[0][1]), color=FOLLOW, width=0.8)
    c.text((x - 1.6, 0.95), "skin wound", pos="above", color=FOLLOW, size="footnotesize")
    c.arrow((x + 1.6, 0.4), (crown[-1][0] + 0.05, crown[-1][1]), color=FOLLOW, width=0.8)
    c.text((x + 1.6, 0.35), "bone marrow", pos="below", color=FOLLOW, size="footnotesize")


@figure("c1-13-division-across-life", size=(5.3, 2.4),
        alt="Four stops in a row. First, a bacterium: a capsule with two copied DNA rings moved to the ends and a "
            "pinch in the middle. Second, a budding yeast: a round mother cell sending one nucleus into a small bud, "
            "with a bud scar on its wall. Third, an animal cell dividing with a full spindle, two poles and three "
            "chromosomes in a row, as in this chapter. Fourth, a whole body drawn as a tree of divisions from one "
            "cell at the root to many at the crown, with arrows at a skin wound and in the bone marrow.")
def division_across_life(c):
    bacterium(c, XS[0])
    yeast(c, XS[1])
    animal(c, XS[2])
    body(c, XS[3])
    for x, name in zip(XS, ("bacterium", "yeast", "animal cell", "a whole body")):
        c.text((x, -1.35), name, pos="below", color="muted", size="footnotesize")
