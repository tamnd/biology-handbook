"""L1, Chapter 7, fig:l1-07-chapter-map (index.md). The path of the chapter in seven stops, one for each section. The
things are not drawn to one scale."""

import numpy as np

from _l1_07 import CODE, ROCK, guppy, larch, moth, rice, seal, sheep, snow, spider, sunflower, w  # noqa: F401
from bhb.figlib import figure


def fish(c, x, y):
    guppy(c, x, y, 1.45)


def flower(c, x, y):
    sunflower(c, x, y - 0.52, 1.15)


def limit(c, x, y):
    t = np.linspace(-5, 5, 40)
    c.path([(x - 0.8, y + 0.62), (x - 0.8, y - 0.45), (x + 0.85, y - 0.45)], color="mutedtext", width=0.8)
    c.segment((x - 0.8, y + 0.5), (x + 0.85, y + 0.5), color="ink", width=0.9, dash="dashed")
    c.path([(x + 0.155 * a, y - 0.42 + 0.86 / (1 + np.exp(-a))) for a in t], color="accent", width=1.6)


def haul(c, x, y):
    c.spline([(x - 0.95, y - 0.45), (x - 0.75, y - 0.18), (x - 0.2, y - 0.12), (x + 0.45, y - 0.14), (x + 0.8, y - 0.22), (x + 0.98, y - 0.45)],
             closed=True, fill=ROCK, color="ink", width=0.8)
    seal(c, x, y - 0.12, 1.45)


def winter(c, x, y):
    sheep(c, x - 0.25, y - 0.45, 1.15)
    snow(c, x + 0.72, y + 0.42, 0.2)
    snow(c, x - 0.62, y + 0.6, 0.15)


def field(c, x, y):
    rice(c, x, y - 0.5, 1.2)
    spider(c, x + 0.62, y - 0.3, 0.62, angle=90)


def cycle(c, x, y):
    larch(c, x, y - 0.27, 1.75, tufts=6)
    moth(c, x + 0.05, y + 0.42, 0.85)


TOP = [(1.15, fish, ["Four streams", "of guppies"]), (3.72, flower, ["A crowd of", "sunflowers"]),
       (6.3, limit, ["A first model", "of a limit"]), (8.87, haul, ["The seals", "come back"])]
LOW = [(1.75, winter, ["Sheep and", "winters"]), (5.0, field, ["A rice field", "without spiders"]),
       (8.25, cycle, ["A moth every", "nine years"])]


@figure("l1-07-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row: a small fish, four streams of guppies; a flower head, a crowd of"
            " sunflowers; a curve like an S under a dashed line, a first model of a limit; a seal on a rock, the seals come back. The"
            " bottom row: a sheep with a snowflake, sheep and winters; a rice plant with a spider, a rice field without spiders; a moth"
            " over a larch twig, a moth every nine years.")
def chapter_map(c):
    for y, stops in ((3.05, TOP), (0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.78)
            for k, line in enumerate(title):
                c.text((x, y - 0.32 - 0.38 * k), "\\strut " + line, pos="center", size="footnotesize")
