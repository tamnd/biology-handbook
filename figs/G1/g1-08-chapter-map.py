"""G1, Chapter 8, fig:chapter-map. The path of the chapter: six stops, from genes that break Mendel's second law to
the exchange seen in the maize chromosome itself.
"""

from _g1_08 import CODE, allele, chromo, knob, w  # noqa: F401
from bhb.figlib import figure


def travel(c, x, y):
    chromo(c, x - 0.16, y, length=0.7, half_width=0.09, colour="ink")
    chromo(c, x + 0.16, y, length=0.7, half_width=0.09, colour="accent")
    for dy in (0.17, -0.17):
        c.circle((x - 0.16, y + dy), 0.06, color="ink", width=0.6, fill="ink")
        c.circle((x + 0.16, y + dy), 0.06, color="accent", width=0.6, fill="accent")


def crossing(c, x, y):
    c.segment((x - 0.2, y - 0.26), (x + 0.2, y + 0.26), color="ink", width=1.3)
    c.segment((x - 0.2, y + 0.26), (x + 0.2, y - 0.26), color="accent", width=1.3)


def bars(c, x, y):
    c.rounded_rect(x - 0.28, y - 0.26, x - 0.12, y + 0.26, 0.0, color="ink", width=0.9, fill="light")
    c.rounded_rect(x + 0.12, y - 0.26, x + 0.28, y - 0.06, 0.0, color="ink", width=0.9, fill="light")


def ruler(c, x, y):
    c.segment((x - 0.3, y), (x + 0.3, y), color="ink", width=1.1)
    for t in (-0.3, -0.1, 0.1, 0.3):
        c.segment((x + t, y), (x + t, y + 0.12), color="ink", width=0.9)


def mapline(c, x, y):
    c.segment((x - 0.3, y), (x + 0.3, y), color="ink", width=1.1)
    for t in (-0.26, -0.18, 0.08, 0.3):
        c.point((x + t, y), color="ink", r=1.6)


def maize(c, x, y):
    chromo(c, x, y, length=0.7, half_width=0.07, colour="ink")
    knob(c, x, y + 0.35, r=0.13)


STOPS = [
    (1.0, travel, ["Genes", "that travel", "together"]),
    (2.8, crossing, ["Crossing over", "breaks", "linkage"]),
    (4.6, bars, ["Measuring", "recombination"]),
    (6.4, ruler, ["Distance", "on a", "chromosome"]),
    (8.2, mapline, ["Sturtevant's", "first", "map"]),
    (10.0, maize, ["Seeing the", "exchange"]),
]


@figure("g1-08-chapter-map", size=(w(0.9), 2.5), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. Genes that travel together: two"
            " chromosomes side by side, each carrying two marked dots. Crossing over breaks linkage: an X shape where"
            " two chromosomes cross. Measuring recombination: a short bar beside a tall bar. Distance on a"
            " chromosome: a ruler marked in units. Sturtevant's first map: a line with five named points. Seeing the"
            " exchange: an ear of maize with a knobbed chromosome.")
def chapter_map(c):
    c.path([(0.4, 0), (10.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.6)
        for k, line in enumerate(title):
            c.text((x, -0.16 - 0.4 * k), line, pos="below", size="footnotesize")
