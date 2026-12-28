"""E1, Chapter 5, fig:e1-05-chapter-map. The path of the chapter in seven stops: four of the finches and the number that
they need, one of the wet years, and two of the moth. Not to scale."""

import math

from _e1_05 import CODE, finch_head, moth, oval, w  # noqa: F401
from bhb.figlib import figure, tint


def island(c, x, y):
    c.spline([(x - 0.62, y - 0.1), (x - 0.36, y + 0.3), (x - 0.12, y + 0.42), (x + 0.02, y + 0.34), (x + 0.2, y + 0.44),
              (x + 0.42, y + 0.24), (x + 0.62, y - 0.1)], color="ink", width=1.0, fill=tint("ink", 0.7))
    for dy, half in ((-0.14, 0.95), (-0.32, 0.75)):
        c.spline([(x - half + 2 * half * k / 24, y + dy + 0.05 * math.sin(k * math.pi / 2)) for k in range(25)],
                 color="muted", width=0.9)


def dry_ground(c, x, y):
    c.circle((x + 0.45, y + 0.42), 0.18, fill=tint("accent", 0.4), color="ink", width=0.8)
    for k in range(8):
        a = math.pi * k / 4
        c.segment((x + 0.45 + 0.25 * math.cos(a), y + 0.42 + 0.25 * math.sin(a)),
                  (x + 0.45 + 0.35 * math.cos(a), y + 0.42 + 0.35 * math.sin(a)), color="ink", width=0.8)
    c.polygon([(x - 0.85, y - 0.05), (x + 0.85, y - 0.05), (x + 0.85, y - 0.4), (x - 0.85, y - 0.4)],
              fill=tint("ink", 0.85), color="ink", width=0.9)
    for q in (-0.5, -0.05, 0.45):
        c.path([(x + q, y - 0.05), (x + q + 0.09, y - 0.18), (x + q - 0.03, y - 0.27), (x + q + 0.05, y - 0.4)],
               color="ink", width=0.8)


def family(c, x, y):
    finch_head(c, x - 0.55, y + 0.12, s=0.4, depth=0.95, width=0.7)
    finch_head(c, x + 0.5, y - 0.1, s=0.27, depth=0.9, width=0.7)


def growth(c, x, y):
    c.circle((x - 0.75, y + 0.16), 0.1, fill="accent", color="ink", width=0.6)
    c.circle((x - 0.75, y - 0.16), 0.1, fill="white", color="ink", width=0.6)
    c.arrow((x - 0.5, y), (x - 0.12, y), color="ink", width=0.9)
    for r in range(3):
        for k in range(4):
            c.circle((x + 0.08 + 0.25 * k, y + 0.27 - 0.27 * r), 0.1, fill="white" if (r, k) == (2, 3) else "accent",
                     color="ink", width=0.6)


def rain(c, x, y):
    cloud = [(-0.35, 0.2, 0.2), (0.0, 0.32, 0.26), (0.36, 0.2, 0.2)]
    for grow, fill in ((0.02, "ink"), (0.0, tint("ink", 0.75))):
        for dx, dy, r in cloud:
            c.circle((x + dx, y + dy), r + grow, fill=fill, color=None)
        c.polygon([(x - 0.35, y - grow), (x + 0.36, y - grow), (x + 0.36, y + 0.24), (x - 0.35, y + 0.24)], fill=fill,
                  color=None)
    for q in (-0.36, -0.12, 0.12, 0.36):
        c.segment((x + q + 0.04, y - 0.1), (x + q - 0.06, y - 0.4), color="ink", width=0.9)


def two_moths(c, x, y):
    moth(c, x - 0.5, y, s=0.42)
    moth(c, x + 0.5, y, s=0.42, dark=True)


def sleeve(c, x, y):
    """A branch inside a sleeve of net."""
    c.spline(oval(x, y, 0.8, 0.34), color="ink", width=0.9, closed=True, fill=tint("ink", 0.93))
    for q in (-0.5, -0.25, 0.0, 0.25, 0.5):
        h = 0.34 * math.sqrt(1 - (q / 0.8) ** 2)
        c.segment((x + q, y - h), (x + q, y + h), color="muted", width=0.5)
    for q in (-0.17, 0.17):
        g = 0.8 * math.sqrt(1 - (q / 0.34) ** 2)
        c.segment((x - g, y + q), (x + g, y + q), color="muted", width=0.5)
    c.segment((x - 1.05, y - 0.04), (x + 1.05, y + 0.04), color="ink", width=2.6)


TOP = [(1.1, island, ["An island", "small enough"]), (3.7, dry_ground, ["The drought", "of 1977"]),
       (6.3, family, ["Beaks run", "in families"]), (8.9, growth, ["Fitness", "as a number"])]
LOW = [(2.1, rain, ["The wet", "years"]), (5.0, two_moths, ["The peppered", "moth"]),
       (7.9, sleeve, ["A better", "test"])]


@figure("e1-05-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: a small island with waves, titled an"
            " island small enough; a sun over cracked ground, titled the drought of 1977; a large bird head joined to a"
            " small one, titled beaks run in families; two dots that become many dots, titled fitness as a number."
            " The bottom row, from left to right: rain falling from a cloud, titled the wet years; a pale moth and a"
            " dark moth, titled the peppered moth; a branch inside a net sleeve, titled a better test.")
def chapter_map(c):
    for y, stops, x0, x1 in ((3.05, TOP, 0.1, 10.0), (0, LOW, 0.1, 10.0)):
        c.path([(x0, y), (x1, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.75)
            for k, line in enumerate(title):
                c.text((x, y - 0.32 - 0.38 * k), "\\strut " + line, pos="center", size="footnotesize")
