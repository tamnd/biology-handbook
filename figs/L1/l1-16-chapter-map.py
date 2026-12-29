"""L1, Chapter 16, fig:l1-16-chapter-map. The path of the chapter in seven stops. Not to scale."""

import math

from _l1_16 import CODE, GREEN, SOIL, WATER, bean, bend, boulder, buffalo, cloud, grass, lake, w, words  # noqa: F401
from bhb.figlib import figure, tint


def pond(c, x, y):
    basin = [*bend((x - 0.85, y + 0.25), (x - 0.7, y - 0.45), (x, y - 0.45)), *bend((x, y - 0.45), (x + 0.7, y - 0.45), (x + 0.85, y + 0.25))]
    c.polygon([(x - 1.05, y + 0.25), *basin, (x + 1.05, y + 0.25), (x + 1.05, y - 0.62), (x - 1.05, y - 0.62)], fill=SOIL, color="ink",
              width=0.8)
    c.polygon([(px, min(py, y + 0.1)) for px, py in basin], fill=WATER, color="water", width=0.7)
    for q in (-0.95, 0.95):
        grass(c, x + q, y + 0.25, 0.3)


def rain(c, x, y):
    cloud(c, x, y - 0.05, 0.62, rain=5)


def animal(c, x, y):
    buffalo(c, x - 0.05, y - 0.55, 1.0, width=0.7)


def curve(c, x, y):
    c.path([(x - 0.8, y + 0.6), (x - 0.8, y - 0.55), (x + 0.85, y - 0.55)], color="ink", width=0.9)
    c.path([(x - 0.7 + 1.45 * k / 100, y - 0.38 + 0.80 * (k / 100) ** 1.4 + 0.09 * math.sin(2 * math.pi * 6 * k / 100)) for k in range(101)],
           color="accent", width=1.3)


def root(c, x, y):
    c.polygon([(x - 0.9, y + 0.3), (x + 0.9, y + 0.3), (x + 0.9, y - 0.62), (x - 0.9, y - 0.62)], fill=SOIL, color=None)
    c.segment((x - 0.9, y + 0.3), (x + 0.9, y + 0.3), color="ink", width=0.8)
    bean(c, x, y + 0.3, 1.3, width=0.7, leaves=1)


def rock(c, x, y):
    boulder(c, x, y - 0.55, 0.95)


def halves(c, x, y):
    lake(c, x, y, 0.27, width=0.7)


TOP = [(1.1, pond, ["How long water", "stays in a pond"]), (3.7, rain, ["Water", "on the move"]),
       (6.3, animal, ["One atom", "of carbon"]), (8.9, curve, ["The breath", "of the air"])]
LOW = [(1.6, root, ["Nitrogen", "and its microbes"]), (5.0, rock, ["Phosphorus", "has no gas"]),
       (8.4, halves, ["A lake", "cut in two"])]


@figure("l1-16-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. Top row: a pond, a cloud with rain, a buffalo, a rising wavy line. Bottom row:"
            " a root with nodules, a grey rock, a lake with one half green. Each stop has the title of its section.")
def chapter_map(c):
    for y, stops in ((3.25, TOP), (0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.95)
            for k, line in enumerate(title):
                words(c, x, y - 0.32 - 0.38 * k, line)
