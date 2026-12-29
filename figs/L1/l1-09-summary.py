"""L1, Chapter 9, fig:l1-09-summary (summary.md). The chapter in four pictures."""

import numpy as np

from _l1_09 import CODE, GREEN, HUNTER, LEAF, SEA, grass, grasshopper, herb, island, lizard, oval, rect, say, spider, stump, thorn_twig, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
X0, X1, Y1 = -1.24, 1.24, 1.28


def enemy(c):
    c.view(X0, X1, 0, Y1)
    for x, spots, big in ((-0.62, ((-0.42, 0.33), (-0.30, 0.33), (-0.05, 0.33), (0.10, 0.33), (0.40, 0.33), (-0.18, 0.44), (0.24, 0.46), (-0.18, 0.60), (0.24, 0.66)), False), (0.62, ((-0.18, 0.80), (0.24, 0.86), (0.24, 0.70), (-0.18, 0.94)), True)):
        rect(c, x - 0.56, 0.10, x + 0.56, 0.20, fill=SEA, color=None)
        island(c, x, 0.17, 0.52, 0.12)
        for u in (-0.18, 0.24):
            c.segment((x + u, 0.28), (x + u, 1.06), color=GREEN, width=1.8)
            for a, b in ((-0.07, 0.0), (0.07, 0.01), (0.0, 0.07)):
                c.polygon(oval(x + u + a, 1.07 + b, 0.08, 0.05, n=18), fill=LEAF, color=GREEN, width=0.6)
        for u, v in spots:
            c.circle((x + u, v), 0.035, fill="accent", color=None, n=16)
        if big:
            lizard(c, x + 0.05, 0.285, 0.46, curled=True, fill=HUNTER, width=0.7)


def day(c):
    c.view(X0, X1, 0, Y1)
    c.path([(-0.95, 0.24), (1.10, 0.24)], color="ink", width=0.8, arrow="->")
    c.path([(-0.95, 0.24), (-0.95, 1.20)], color="ink", width=0.8, arrow="->")
    x = np.linspace(0, 1.95, 80)
    c.segment((-0.95, 1.06), (1.02, 1.06), color="muted", width=0.9, dash="dashed")
    c.path(np.stack([-0.95 + x, 0.24 + 0.82 * x / (x + 0.28)], axis=1), color="accent", width=1.6)
    say(c, 0.05, 0.12, "prey", color="mutedtext")
    say(c, -0.90, 1.20, "meals", pos="right", gap=0, color="mutedtext")


def plant(c):
    c.view(X0, X1, 0, Y1)
    c.segment((-1.15, 0.12), (-0.10, 0.12), color="muted", width=1.0)
    stump(c, -0.62, 0.12, 1.00, 4)
    thorn_twig(c, 0.12, 0.40, 1.02, 24)


def fear(c):
    c.view(X0, X1, 0, Y1)
    c.segment((-1.05, 0.10), (1.05, 0.10), color="muted", width=1.0)
    grass(c, -0.62, 0.10, 0.92, width=1.4)
    herb(c, 0.42, 0.10, 0.78)
    grasshopper(c, 0.62, 0.47, 0.42, angle=12)
    spider(c, -0.02, 0.95, 0.52, -35, glued=True)


@figure("l1-09-summary", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four panels. Panel a, the enemy: two islands with dots for lizards; with the enemy there are fewer dots and they sit higher. Panel b, the day: a curve of meals against prey that rises and"
            " bends towards a dashed line. Panel c, the plant: a cut stem with several new shoots beside a twig with thorns. Panel d, the fear: a spider with a closed mouth above a grasshopper that"
            " sits on a herb and not on the grass.")
def summary(a, b, c, d):
    for panel, draw, words in ((a, enemy, "the enemy"), (b, day, "the day"), (c, plant, "the plant"), (d, fear, "the fear")):
        draw(panel)
        panel.caption = words
