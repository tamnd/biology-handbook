"""G1, Chapter 4, fig:chapter-map. The path of the chapter: five stops, from the parallel between chromosomes and
Mendel's factors to the many ways a sex is set. Not to scale.
"""

from _g1_04 import CODE, chromo, fly, female, male, w  # noqa: F401
from bhb.figlib import figure


def two_pairs(c, x, y):
    chromo(c, x - 0.35, y, length=0.42, half_width=0.06, colour="ink")
    chromo(c, x - 0.18, y, length=0.42, half_width=0.06, colour="accent")
    chromo(c, x + 0.15, y, length=0.26, half_width=0.06, colour="ink")
    chromo(c, x + 0.3, y, length=0.26, half_width=0.06, colour="accent")


def odd_pair(c, x, y):
    chromo(c, x - 0.16, y, length=0.42, half_width=0.06, colour="ink")
    chromo(c, x + 0.14, y, length=0.24, half_width=0.06, colour="ink")


def white_fly(c, x, y):
    fly(c, x, y + 0.02, eye="white", s=0.7)


def exceptional(c, x, y):
    chromo(c, x - 0.2, y, length=0.4, half_width=0.055, colour="ink")
    chromo(c, x, y, length=0.4, half_width=0.055, colour="ink")
    chromo(c, x + 0.2, y, length=0.22, half_width=0.055, colour="ink")


def sexes(c, x, y):
    female(c, x - 0.22, y, s=0.7)
    male(c, x + 0.18, y, s=0.7)


STOPS = [
    (1.0, two_pairs, ["Two of each", "in a cell"]),
    (3.0, odd_pair, ["The odd", "pair"]),
    (5.0, white_fly, ["Morgan's", "white-eyed fly"]),
    (7.0, exceptional, ["The exceptional", "flies"]),
    (9.0, sexes, ["Many ways to", "make a sex"]),
]


@figure("g1-04-chapter-map", size=(w(0.9), 2.5), aspect="auto",
        alt="A path with five stops, left to right, each with a small icon. Two of each in a cell: two pairs of"
            " chromosomes, a long pair and a short pair. The odd pair: one long and one short chromosome side by"
            " side. Morgan's white-eyed fly: a fruit fly with open eyes. The exceptional flies: three chromosomes,"
            " an extra one in the set. Many ways to make a sex: a female glyph and a male glyph side by side.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
