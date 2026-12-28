"""E1, Chapter 10, fig:e1-10-summary (summary.md). The three parts of the chapter: the count, the genes and the moving
target. Our own drawing."""

import math

from _e1_10 import CODE, GREY, block, female, male, sheet, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [3.5, 2.65, 1.8]


def strand(p, x0, x1, y, marks, name=""):
    """A set of genes as a bar, with a coloured mark for each helpful change."""
    block(p, x0, x1, y - 0.11, y + 0.11, "white")
    for x, letter in marks:
        block(p, x - 0.11, x + 0.11, y - 0.11, y + 0.11, "accent" if letter == "A" else "ink")
        words(p, x, y + 0.36, letter)


@figure("e1-10-summary", size=(w(1), 2.05), panels=3, cols=3,
        alt="Three panels. Panel a, the count: one dot above two dots above four dots, for the clone, beside one "
            "dot and one square in each of three rows, for sex, with the words ratio times 2. Panel b, the genes: "
            "a bar with a mark A and a bar with a mark B lead by arrows to one bar with both marks. Panel c, the "
            "moving target: two wave lines, one for the common host and one for its parasite, which follows with "
            "a delay.")
def summary(a, b, d):
    for p, cap in ((a, "the count"), (b, "the genes"), (d, "the moving target")):
        sheet(p, 4.3, 4.0)
        p.caption = cap
    for k, y in enumerate(ROWS):
        for i in range(2 ** k):
            x = 1.15 + 2.0 * ((i + 0.5) / 2 ** k - 0.5)
            if k < 2:
                for j in (2 * i, 2 * i + 1):
                    a.segment((x, y), (1.15 + 2.0 * ((j + 0.5) / 2 ** (k + 1) - 0.5), ROWS[k + 1]), color="muted",
                              width=0.8)
        if k < 2:
            for dx in (0.0, 0.7):
                a.segment((3.0, y), (3.0 + dx, ROWS[k + 1]), color="muted", width=0.8)
    for k, y in enumerate(ROWS):
        for i in range(2 ** k):
            female(a, 1.15 + 2.0 * ((i + 0.5) / 2 ** k - 0.5), y, 0.13, "accent")
        female(a, 3.0, y, 0.13, "accent")
        male(a, 3.7, y, 0.12)
    words(a, 1.15, 1.2, "clone")
    words(a, 3.35, 1.2, "sex")
    words(a, 2.15, 0.35, "ratio times 2")
    strand(b, 0.2, 1.9, 3.1, [(0.65, "A")])
    strand(b, 2.4, 4.1, 3.1, [(3.65, "B")])
    b.arrow((1.05, 2.8), (1.85, 1.75), color="ink", width=1.0)
    b.arrow((3.25, 2.8), (2.45, 1.75), color="ink", width=1.0)
    strand(b, 1.3, 3.0, 1.1, [(1.75, "A"), (2.55, "B")])
    words(b, 2.15, 0.35, "both in one body")
    d.arrow((0.2, 0.95), (4.2, 0.95), color="ink", width=0.9)
    words(d, 2.2, 0.55, "time", color="mutedtext")
    wave = [0.25 + 3.8 * k / 80 for k in range(81)]
    turn = 2 * math.pi / 2.1
    d.path([(x, 2.1 + 0.75 * math.cos(turn * (x - 0.75))) for x in wave], color="ink", width=1.4)
    d.path([(x, 2.1 + 0.75 * math.cos(turn * (x - 1.3))) for x in wave], color="accent", width=1.4, dash="dashed")
    words(d, 0.75, 3.1, "host")
    words(d, 1.45, 3.1, "parasite", pos="right", color="accent", gap=0)
