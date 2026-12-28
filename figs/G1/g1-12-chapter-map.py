"""G1, Chapter 12, fig:chapter-map. The path of the chapter: five stops. The first four change the shape of one
chromosome, by losing, doubling, turning or swapping a stretch; the last changes the count of whole sets. Not to
scale.
"""

from _g1_12 import CODE, bands, hbar, w  # noqa: F401
from bhb.figlib import figure, tint

HW = 0.13


def missing(c, x, y):
    hbar(c, x - 0.75, x - 0.15, y, hw=HW, fill="white")
    hbar(c, x + 0.15, x + 0.75, y, hw=HW, fill="white")
    bands(c, [x - 0.55, x - 0.35, x + 0.35, x + 0.55], y, hw=HW, width=1.2)
    c.text((x, y + 0.12), "gap", pos="above", size="footnotesize", color="mutedtext")


def doubled(c, x, y):
    hbar(c, x - 0.75, x + 0.75, y, hw=HW, fill="white")
    bands(c, [x - 0.55, x - 0.38, x + 0.38, x + 0.55], y, hw=HW, width=1.2)
    bands(c, [x - 0.17, x - 0.07, x + 0.09, x + 0.19], y, hw=HW, colour="accent", width=1.9)


def turned(c, x, y):
    hbar(c, x - 0.75, x + 0.75, y, hw=HW, fill="white")
    bands(c, [x - 0.55, x - 0.4, x + 0.4, x + 0.55], y, hw=HW, width=1.2)
    bands(c, [x - 0.2, x, x + 0.2], y, hw=HW, colour="accent", width=1.9)
    c.arc((x, y + 0.18), 0.27, 15, 165, color="muted", width=1.0, arrow="<-")


def swapped(c, x, y):
    dark, lite = tint("ink", 0.45), tint("accent", 0.4)
    for dy, one, two in ((0.2, dark, lite), (-0.2, lite, dark)):
        hbar(c, x - 0.75, x + 0.75, y + dy, hw=HW, fill=one)
        hbar(c, x + 0.25, x + 0.75, y + dy, hw=HW, fill=two)


def whole_sets(c, x, y):
    for dy in (0.32, 0.0, -0.32):
        hbar(c, x - 0.75, x + 0.75, y + dy, hw=0.11, fill="white")
        bands(c, [x - 0.5, x - 0.17, x + 0.17, x + 0.5], y + dy, hw=0.11, width=1.0)


STOPS = [
    (1.0, missing, ["A piece", "goes missing"]),
    (3.0, doubled, ["A piece", "doubled"]),
    (5.0, turned, ["A piece", "turned around"]),
    (7.0, swapped, ["Pieces", "swapped"]),
    (9.0, whole_sets, ["Whole", "sets"]),
]


@figure("g1-12-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with five stops, left to right, each with a small icon drawn as a chromosome bar with"
            " cross-bands. A piece goes missing: a bar with one segment cut out and a gap. A piece doubled: a"
            " bar with one segment drawn twice in a row. A piece turned around: a bar with a curved arrow over"
            " its three middle bands. Pieces swapped: two different bars, each carrying a piece that came from"
            " the other. Whole sets: three identical bars stacked together, standing for three sets of"
            " chromosomes.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.75)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
