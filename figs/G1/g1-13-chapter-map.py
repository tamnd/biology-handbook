"""G1, Chapter 13, fig:chapter-map. The path of the chapter: six stops, from the test that finds a non-Mendelian

pattern to the elements that rig their own transmission. Not to scale.
"""

import math

from _g1_13 import CODE, LEAF, MITO, snail, tag, w  # noqa: F401
from bhb.figlib import figure


def reciprocal_icon(c, x, y):
    c.arrow((x - 0.3, y - 0.18), (x + 0.3, y + 0.18), color="muted", width=0.9)
    c.arrow((x - 0.3, y + 0.18), (x + 0.3, y - 0.18), color="ink", width=0.9)


def organelle_icon(c, x, y):
    c.circle((x, y), 0.34, color="ink", width=1.0, fill="white")
    pts = [(x + 0.14 * math.cos(math.radians(t)), y + 0.09 * math.sin(math.radians(t))) for t in range(0, 360, 40)]
    c.spline(pts, color="ink", width=0.8, closed=True, fill=MITO)
    c.circle((x, y), 0.055, color="muted", width=0.7, fill="white")


def egg_sperm_icon(c, x, y):
    c.circle((x - 0.12, y), 0.26, color="ink", width=1.0, fill="white")
    c.circle((x + 0.28, y), 0.07, color="ink", width=0.9, fill="white")
    c.arrow((x - 0.12, y), (x + 0.16, y), color="muted", width=0.8)


def snail_icon(c, x, y):
    snail(c, x, y + 0.25, s=0.3, left=False, fill="white")


def parent_mark_icon(c, x, y):
    tag(c, x - 0.26, y, s=0.14)
    tag(c, x + 0.26, y, s=0.14, colour="accent")
    c.text((x - 0.26, y - 0.3), "mother", pos="below", size="scriptsize", color="mutedtext")
    c.text((x + 0.26, y - 0.3), "father", pos="below", size="scriptsize", color="mutedtext")


def coin_icon(c, x, y):
    c.circle((x - 0.2, y), 0.16, color="ink", width=1.0, fill="light")
    c.circle((x + 0.2, y), 0.16, color="ink", width=1.0, fill="light")
    c.text((x - 0.2, y), "H", pos="center", size="scriptsize")
    c.text((x + 0.2, y), "H", pos="center", size="scriptsize")


STOPS = [
    (1.0, reciprocal_icon, ["When reciprocals", "disagree"]),
    (3.0, organelle_icon, ["Genes outside", "the nucleus"]),
    (5.0, egg_sperm_icon, ["Inherited through", "the mother"]),
    (7.0, snail_icon, ["The mother's", "genotype"]),
    (9.0, parent_mark_icon, ["Which parent the", "gene came from"]),
    (11.0, coin_icon, ["Genes that", "cheat the coin"]),
]


@figure("g1-13-chapter-map", size=(w(0.9), 2.6), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. When reciprocals disagree: two crossing"
            " arrows, one up and one down, that give different results. Genes outside the nucleus: a cell with a small"
            " ring of DNA in a mitochondrion. Inherited through the mother: a large egg and a tiny sperm, with an"
            " arrow from the egg. The mother's genotype: a snail shell with an arrow from the parent snail. Which"
            " parent the gene came from: one allele tagged father and one tagged mother. Genes that cheat the coin: a"
            " coin landing the same side up twice.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 1.05)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
