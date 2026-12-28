"""G1, Chapter 13, fig:chapter-map. The path of the chapter: six stops, from the test that finds a non-Mendelian

pattern to the elements that rig their own transmission. Not to scale.
"""

import math

from _g1_13 import CODE, MITO, egg, snail, sperm, tag, w  # noqa: F401
from bhb.figlib import figure, tint


def reciprocal_icon(c, x, y):
    c.arrow((x - 0.45, y - 0.3), (x + 0.45, y + 0.3), color="muted", width=1.1)
    c.arrow((x - 0.45, y + 0.3), (x + 0.45, y - 0.3), color="ink", width=1.1)


def organelle_icon(c, x, y):
    c.circle((x, y), 0.55, color="ink", width=1.0, fill="white")
    pts = [(x + 0.32 * math.cos(math.radians(t)), y + 0.21 * math.sin(math.radians(t))) for t in range(0, 360, 40)]
    c.spline(pts, color="ink", width=0.8, closed=True, fill=tint(MITO, 0.6))
    c.circle((x, y), 0.1, color=MITO, width=1.0, fill=None)


def egg_sperm_icon(c, x, y):
    egg(c, x - 0.25, y, 0.5, MITO, n=8)
    c.arrow((x + 0.32, y), (x + 0.8, y), color="muted", width=1.0)
    sperm(c, x + 0.42, y + 0.42, 0.32, MITO, left=True)


def snail_icon(c, x, y):
    snail(c, x, y, s=0.55, left=True)


def parent_mark_icon(c, x, y):
    for dx, word, colour in ((-0.5, "mother", "ink"), (0.5, "father", "accent")):
        tag(c, x + dx, y - 0.2, s=0.2, colour=colour)
        c.text((x + dx, y + 0.12), word, pos="above", size="footnotesize", color="mutedtext")


def coin_icon(c, x, y):
    for dx in (-0.36, 0.36):
        c.circle((x + dx, y), 0.31, color="ink", width=1.0, fill="light")
        c.text((x + dx, y), "H", pos="center", size="footnotesize")


STOPS = [
    (1.0, reciprocal_icon, ["When", "reciprocals", "disagree"]),
    (3.0, organelle_icon, ["Genes", "outside", "the nucleus"]),
    (5.0, egg_sperm_icon, ["Inherited", "through", "the mother"]),
    (7.0, snail_icon, ["The mother's", "genotype"]),
    (9.0, parent_mark_icon, ["Which parent", "the gene", "came from"]),
    (11.0, coin_icon, ["Genes that", "cheat", "the coin"]),
]


@figure("g1-13-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. When reciprocals disagree: two"
            " crossing arrows, one up and one down, that give different results. Genes outside the nucleus: a"
            " cell with a small ring of DNA in a mitochondrion. Inherited through the mother: a large egg and a"
            " tiny sperm, with an arrow from the egg. The mother's genotype: a pond snail whose shell opens on"
            " the left. Which parent the gene came from: one allele tagged father and one tagged mother. Genes"
            " that cheat the coin: a coin landing the same side up twice.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.85)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
