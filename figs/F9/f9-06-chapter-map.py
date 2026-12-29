"""F9, Chapter 6, fig:f9-06-chapter-map. The six stops of the chapter with a year for each. Not to scale."""

from _f9_06 import BROTH, CODE, SPOTS, blob, bulb, cell, dish, jar, meat, tube, w, words  # noqa: F401
from bhb.figlib import figure, tint


def closed_jar(c, x, y):
    jar(c, x, y - 0.6, 1.0, 1.15, 1.0)
    meat(c, x, y - 0.38, 0.45)
    c.polygon([(x - 0.52, y + 0.5), (x + 0.52, y + 0.5), (x + 0.44, y + 0.66), (x - 0.44, y + 0.66)], fill="light", width=0.9)


def bent_flask(c, x, y):
    bulb(c, x - 0.3, y - 0.2, 0.45, 0.1, fill=BROTH, width=1.0)
    tube(c, [(x - 0.3, y + 0.23), (x - 0.25, y + 0.6), (x + 0.1, y + 0.72), (x + 0.32, y + 0.35), (x + 0.55, y + 0.08),
             (x + 0.75, y + 0.42)], 0.07, 0.9)


def two_cells(c, x, y):
    cell(c, x - 0.38, y, 0.42, width=1.0)
    cell(c, x + 0.42, y, 0.42, width=1.0)


def basin(c, x, y):
    c.polygon([(x - 0.8, y + 0.15), (x + 0.8, y + 0.15), (x + 0.5, y - 0.45), (x - 0.5, y - 0.45)], fill="white", width=1.0)
    c.polygon([(x - 0.72, y), (x + 0.72, y), (x + 0.5, y - 0.45), (x - 0.5, y - 0.45)], fill=tint("ink", 0.8), color="ink", width=0.8)
    for dx in (-0.25, 0.05, 0.35):
        blob(c, x + dx, y + 0.4, 0.18, 0.32, fill="muted")


def jelly(c, x, y):
    dish(c, x, y + 0.02, 0.62, SPOTS, 1.0)


def hut(c, x, y):
    c.polygon([(x - 0.6, y - 0.5), (x + 0.6, y - 0.5), (x + 0.6, y + 0.1), (x - 0.6, y + 0.1)], fill="white", width=1.0)
    c.polygon([(x - 0.13, y - 0.5), (x + 0.17, y - 0.5), (x + 0.17, y - 0.08), (x - 0.13, y - 0.08)], fill="light", width=0.8)
    c.polygon([(x - 0.82, y + 0.05), (x + 0.82, y + 0.05), (x + 0.35, y + 0.65), (x - 0.35, y + 0.65)],
              fill=tint("accent", 0.7), width=1.0)
    for k in range(7):
        c.segment((x - 0.66 + 0.22 * k, y + 0.1), (x - 0.3 + 0.1 * k, y + 0.6), color="ink", width=0.5)


STOPS = [(closed_jar, ["Closed jars", "1668"]), (bent_flask, ["Two flasks", "1864"]), (two_cells, ["A cell divides", "1852"]),
         (basin, ["Washed hands", "1847"]), (jelly, ["A dish of jelly", "1882"]), (hut, ["Hong Kong", "1894"])]


@figure("f9-06-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six numbered stops, each with an icon, a title and a year. 1 closed jars, 1668. 2 two flasks, 1864."
            " 3 a cell divides, 1852. 4 washed hands, 1847. 5 a dish of jelly, 1882. 6 Hong Kong, 1894.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.6 + 2.5 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.1 if up else 2.35)
        words(c, x, 6.65 if up else 0.85, title, 0.5)
