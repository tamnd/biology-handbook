"""G1, Chapter 10, fig:chapter-map. The path of the chapter: five stops, from the four products of one meiosis to
gene conversion. Not to scale.
"""

from _g1_10 import CODE, four_spore_cluster, w  # noqa: F401
from bhb.figlib import figure


def products(c, x, y):
    for dx in (-0.18, 0.18):
        c.circle((x + dx, y + 0.18), 0.12, color="ink", width=0.9, fill="accent")
        c.circle((x + dx, y - 0.18), 0.12, color="ink", width=0.9, fill="white")


def ordered(c, x, y):
    for i, a in enumerate("AAaa"):
        fill = "accent" if a == "A" else "white"
        c.circle((x, y + 0.33 - 0.22 * i), 0.1, color="ink", width=0.8, fill=fill)


def centromere(c, x, y):
    c.segment((x - 0.3, y), (x + 0.3, y), color="muted", width=1.0)
    c.circle((x, y), 0.1, color="ink", width=0.9, fill="ink")
    c.circle((x + 0.3, y + 0.18), 0.08, color="ink", width=0.8, fill="accent")


def yeast_three(c, x, y):
    four_spore_cluster(c, x, y, "AAaa", "BBbb", r=0.1, d=0.17)


def conversion(c, x, y):
    for i, a in enumerate("AAAa"):
        fill = "accent" if a == "A" else "white"
        c.circle((x, y + 0.33 - 0.22 * i), 0.1, color="ink", width=0.8, fill=fill)


STOPS = [
    (1.0, products, ["Four products", "of one meiosis"]),
    (3.0, ordered, ["Ordered asci", "in Neurospora"]),
    (5.0, centromere, ["Distance from", "the centromere"]),
    (7.0, yeast_three, ["Unordered", "tetrads in yeast"]),
    (9.0, conversion, ["Gene", "conversion"]),
]


@figure("g1-10-chapter-map", size=(w(0.9), 2.5), aspect="auto",
        alt="A path with five stops, left to right, each with a small icon. Four products of one meiosis: four"
            " spores, two dark and two pale. Ordered asci in Neurospora: four spores in a column, two dark then two"
            " pale. Distance from the centromere: a line with a dot for the centromere and a dark allele mark off to"
            " one side. Unordered tetrads in yeast: four spores in a round cluster, each marked for two genes. Gene"
            " conversion: a column of four spores, three dark and one pale, instead of the usual two and two.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 1.0)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
