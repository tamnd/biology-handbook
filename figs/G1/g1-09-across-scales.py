"""G1, Chapter 9, fig:across-scales. One idea at four scales: a crossover is one event at the molecule, and a map

distance is the count of such events along a chromosome. The molecule exchanges strands; the chromosome shows a
chiasma; the map places genes on a line with distances; the genome has one such map for each chromosome.
"""

import math

from _g1_09 import CODE, WILD, w  # noqa: F401
from bhb.figlib import figure


def dna_swap(c, x, y):
    for dx in (-0.3, 0.3):
        pts = [(x + dx * math.cos(math.pi * t / 12.0), y - 0.6 + t / 20.0) for t in range(0, 25)]
        c.spline(pts, color="ink", width=1.0)
    c.segment((x - 0.3, y), (x + 0.3, y), color="accent", width=1.2)


def chiasma(c, x, y):
    c.spline([(x - 0.5, y + 0.45), (x, y), (x + 0.5, y - 0.45)], color="ink", width=1.2)
    c.spline([(x - 0.5, y - 0.45), (x, y), (x + 0.5, y + 0.45)], color="accent", width=1.2)


def map_line(c, x, y):
    c.segment((x - 0.5, y), (x + 0.5, y), color="ink", width=1.4)
    for dx in (-0.4, -0.05, 0.45):
        c.circle((x + dx, y), 0.09, color="ink", width=1.0, fill=WILD)


def genome(c, x, y):
    for k, dy in enumerate((0.4, 0.0, -0.4)):
        c.segment((x - 0.45, y + dy), (x + 0.45, y + dy), color="ink", width=1.2)
        for dx in (-0.3, 0.1, 0.35):
            c.circle((x + dx, y + dy), 0.075, color="ink", width=0.8, fill=WILD)


LEVELS = [
    (1.2, dna_swap, "molecule: strands exchange"),
    (4.1, chiasma, "chromosome: a chiasma"),
    (7.0, map_line, "map: genes on a line"),
    (9.9, genome, "genome: one map per chromosome"),
]


@figure("g1-09-across-scales", size=(w(1), 2.8), aspect="equal",
        alt="Four panels in a row, each a scale of the same idea. The molecule panel shows two DNA strands with"
            " a coloured bar where they exchange. The chromosome panel shows two threads crossing once, a"
            " chiasma. The map panel shows a line with three gene dots on it. The genome panel shows three such"
            " lines stacked, each with its own dots. Labels name the four scales from molecule to genome. A line"
            " above the panels reads a map distance counts crossovers.")
def across_scales(c):
    for x, icon, label in LEVELS:
        icon(c, x, 1.8)
        words = label.split(": ")
        c.text((x, 0.85), words[0] + ":", pos="center", size="footnotesize")
        c.text((x, 0.45), words[1], pos="center", size="footnotesize", color="mutedtext")
    for k in range(len(LEVELS) - 1):
        x0 = LEVELS[k][0]
        x1 = LEVELS[k + 1][0]
        c.segment((x0 + 0.7, 1.8), (x1 - 0.7, 1.8), color="muted", width=0.9, arrow="->")
    c.text((5.5, 2.7), "a map distance counts crossovers", pos="center", size="footnotesize", color="mutedtext")
