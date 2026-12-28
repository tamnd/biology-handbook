"""G1, Chapter 10, fig:chapter-map. The path of the chapter: five stops, from the four products of one meiosis to
gene conversion. Not to scale.
"""

from _g1_10 import CODE, four_spore_cluster, w  # noqa: F401
from bhb.figlib import figure


def products(c, x, y):
    for dx in (-0.18, 0.18):
        c.circle((x + dx, y + 0.18), 0.14, color="ink", width=0.9, fill="accent")
        c.circle((x + dx, y - 0.18), 0.14, color="ink", width=0.9, fill="white")


def ordered(c, x, y):
    c.rounded_rect(x - 0.17, y - 0.73, x + 0.17, y + 0.73, 0.17, color="muted", width=0.8)
    for i, a in enumerate("AAAAaaaa"):
        fill = "accent" if a == "A" else "white"
        c.circle((x, y + 0.58 - 0.165 * i), 0.08, color="ink", width=0.8, fill=fill)


def centromere(c, x, y):
    c.segment((x - 0.45, y), (x + 0.45, y), color="muted", width=1.0)
    c.circle((x - 0.3, y), 0.1, color="ink", width=0.9, fill="ink")
    c.circle((x + 0.3, y), 0.1, color="ink", width=0.8, fill="accent")


def yeast_three(c, x, y):
    four_spore_cluster(c, x, y, "AAaa", "BBbb", r=0.1, d=0.17)


def conversion(c, x, y):
    c.rounded_rect(x - 0.17, y - 0.73, x + 0.17, y + 0.73, 0.17, color="muted", width=0.8)
    for i, a in enumerate("AAAAAAaa"):
        fill = "accent" if a == "A" else "white"
        c.circle((x, y + 0.58 - 0.165 * i), 0.08, color="ink", width=0.8, fill=fill)


STOPS = [
    (1.0, products, ["Four products", "of one meiosis"]),
    (3.0, ordered, ["Ordered asci", "in Neurospora"]),
    (5.0, centromere, ["Distance from", "the centromere"]),
    (7.0, yeast_three, ["Unordered", "tetrads", "in yeast"]),
    (9.0, conversion, ["Gene", "conversion"]),
]


@figure("g1-10-chapter-map", size=(w(0.9), 2.5), aspect="equal",
        alt="A path with five stops, left to right, each with a small icon. Four products: four round cells,"
            " two dark and two pale. Ordered asci: a tall sac with four stacked pairs of spores. Centromere"
            " distance: a short line with a dark dot for the centromere and a coloured dot for the gene."
            " Unordered tetrads in yeast: four loose spores in a round sac. Gene conversion: a stack of spores"
            " reading six dark and two light instead of four and four.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 1.05)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.4 * k), line, pos="below", size="footnotesize")
