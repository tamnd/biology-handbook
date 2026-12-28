"""G1, Chapter 1, fig:chapter-map. The path of the chapter: six stops, from the puzzle of resemblance to a measurement

the reader makes. The last two stops are the reader's own work. Not to scale.
"""

from _g1_01 import CODE, bean, common_flower, peloric_flower, tag, w  # noqa: F401
from bhb.figlib import figure, tint


def parent_child(c, x, y):
    c.circle((x - 0.16, y), 0.2, color="ink", width=1.0)
    c.circle((x + 0.18, y - 0.04), 0.12, color="ink", width=1.0)


def paint_pots(c, x, y):
    c.circle((x - 0.3, y), 0.13, color="ink", width=1.0, fill=tint("ink", 0.7))
    c.circle((x - 0.3, y - 0.26), 0.13, color="ink", width=1.0, fill="white")
    c.arrow((x - 0.1, y - 0.13), (x + 0.12, y - 0.13), color="muted", width=0.8)
    c.circle((x + 0.3, y - 0.13), 0.15, color="ink", width=1.0, fill=tint("ink", 0.35))


def flower_return(c, x, y):
    peloric_flower(c, x - 0.48, y, s=0.17)
    c.text((x, y), "...", pos="center", size="footnotesize", color="muted")
    peloric_flower(c, x + 0.48, y, s=0.17)


def beans_row(c, x, y):
    bean(c, x - 0.52, y, length=0.32, height=0.17, fill=tint("ink", 0.3))
    bean(c, x, y, length=0.54, height=0.28, fill=tint("ink", 0.3))
    bean(c, x + 0.56, y, length=0.42, height=0.22, fill=tint("ink", 0.3))


def tag_and_flower(c, x, y):
    tag(c, x - 0.34, y, s=0.22)
    common_flower(c, x + 0.34, y, s=0.24)


def ruler_bean(c, x, y):
    c.segment((x - 0.5, y - 0.22), (x + 0.5, y - 0.22), color="ink", width=1.0)
    for t in (-0.5, -0.25, 0.0, 0.25, 0.5):
        c.tick((x + t, y - 0.22), (0, 1), length=3.0)
    bean(c, x, y + 0.05, length=0.6, height=0.3, fill=tint("ink", 0.3))


STOPS = [
    (1.0, parent_child, ["The puzzle", "of resemblance"]),
    (3.0, paint_pots, ["Why blending", "fails"]),
    (5.0, flower_return, ["A trait", "that returns"]),
    (7.0, beans_row, ["Johannsen's", "beans"]),
    (9.0, tag_and_flower, ["Genotype and", "phenotype"]),
    (11.0, ruler_bean, ["Measure", "the spread"]),
]


@figure("g1-01-chapter-map", size=(w(0.9), 2.5), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. The puzzle of resemblance: a parent and a"
            " child. Why blending fails: two paint pots mixing to one grey. A trait that returns: a flower, gone, then"
            " back. Johannsen's beans: a row of beans of different sizes. Genotype and phenotype: a hidden tag beside"
            " a visible flower. Measure the spread: a ruler under a bean. The last two stops are about your own work.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.2 - 0.42 * k), line, pos="below", size="footnotesize")
    c.brace((11.9, -1.45), (8.1, -1.45), "your own work", math=False)
