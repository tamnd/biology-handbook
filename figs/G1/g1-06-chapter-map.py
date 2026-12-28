"""G1, Chapter 6, fig:chapter-map. The path of the chapter: six stops, from two genes that share one pathway to the

one gene, one enzyme rule that ties a gene to a single step. Not to scale.
"""

from _g1_06 import BLACK, BROWN, CODE, GREEN, PURPLE, WHITE, YELLOW, petal_flower, tag, w  # noqa: F401
from bhb.figlib import figure


def _cross(c, x, y, s=0.12, color="accent"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.2)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.2)


def two_in_pathway(c, x, y):
    c.circle((x - 0.55, y), 0.11, color="ink", width=0.9, fill="white")
    c.circle((x, y), 0.11, color="ink", width=0.9, fill="white")
    c.circle((x + 0.55, y), 0.13, color="ink", width=0.9, fill=PURPLE)
    c.arrow((x - 0.44, y), (x - 0.12, y), color="muted", width=0.8)
    c.arrow((x + 0.12, y), (x + 0.44, y), color="muted", width=0.8)
    tag(c, x - 0.28, y + 0.34, s=0.13)
    tag(c, x + 0.28, y + 0.34, s=0.13)


def two_whites(c, x, y):
    petal_flower(c, x - 0.5, y + 0.21, r=0.13, fill=WHITE)
    petal_flower(c, x - 0.5, y - 0.21, r=0.13, fill=WHITE)
    c.arrow((x - 0.2, y), (x + 0.12, y), color="muted", width=0.8)
    petal_flower(c, x + 0.5, y, r=0.22, fill=PURPLE)


def three_coats(c, x, y):
    for k, col in enumerate([BLACK, BROWN, YELLOW]):
        c.circle((x - 0.42 + 0.42 * k, y), 0.17, color="ink", width=0.9, fill=col)
    _cross(c, x + 0.42, y, s=0.17)


def cover_colour(c, x, y):
    c.polygon([(x - 0.3, y - 0.26), (x + 0.3, y - 0.26), (x + 0.3, y + 0.26), (x - 0.3, y + 0.26)],
              fill=YELLOW, color="ink", width=0.9)
    c.polygon([(x - 0.12, y - 0.3), (x + 0.34, y - 0.3), (x + 0.34, y + 0.3), (x - 0.12, y + 0.3)],
              fill=WHITE, color="ink", width=0.9)


def two_for_one(c, x, y):
    tag(c, x - 0.4, y + 0.22, s=0.15)
    tag(c, x - 0.4, y - 0.22, s=0.15)
    c.arrow((x - 0.14, y + 0.2), (x + 0.16, y + 0.04), color="muted", width=0.8)
    c.arrow((x - 0.14, y - 0.2), (x + 0.16, y - 0.04), color="muted", width=0.8)
    c.arrow((x + 0.24, y), (x + 0.6, y), color="muted", width=1.0)


def mould_dish(c, x, y):
    c.circle((x, y), 0.36, color="ink", width=1.0, fill="light")
    c.circle((x, y), 0.28, color="muted", width=0.7, fill="white")
    _cross(c, x, y, s=0.12)


STOPS = [
    (1.0, two_in_pathway, ["Two genes,", "one", "pathway"]),
    (3.0, two_whites, ["Two whites", "make", "a purple"]),
    (5.0, three_coats, ["A colour", "that hides", "a colour"]),
    (7.0, cover_colour, ["A gene that", "covers", "the rest"]),
    (9.0, two_for_one, ["Two genes", "for one job"]),
    (11.0, mould_dish, ["One gene,", "one enzyme"]),
]


@figure("g1-06-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. Two genes in one pathway: two arrows in a"
            " row, each tagged with a gene, leading to a coloured dot. Two whites make a purple: two white flowers"
            " giving a purple one. A colour that hides a colour: three coat colours, one crossed out. A gene that"
            " covers the rest: a white block painted over a colour. Two genes for one job: two tags both pointing at"
            " the same step. One gene, one enzyme: a mould on a dish with a single blocked step.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.72)
        for k, line in enumerate(title):
            c.text((x, -0.16 - 0.42 * k), line, pos="below", size="footnotesize")
