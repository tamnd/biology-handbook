"""G1, Chapter 2, fig:chapter-map. The path of the chapter: six stops, from Mendel's peas and his counts to the two

tools, the Punnett square and the branch diagram, that predict any cross. Not to scale.
"""

from _g1_02 import CODE, pod, round_seed, tag, w, wrinkled_seed  # noqa: F401
from bhb.figlib import figure, tint


def peas(c, x, y):
    pod(c, x, y, length=0.8, kind="inflated", fill=tint("accent", 0.4))


def vanish_return(c, x, y):
    round_seed(c, x - 0.4, y, r=0.18, fill=tint("accent", 0.5))
    c.arrow((x - 0.14, y), (x + 0.14, y), color="muted", width=0.8)
    wrinkled_seed(c, x + 0.42, y, r=0.18)


def carrier(c, x, y):
    c.segment((x, y - 0.35), (x, y + 0.05), color="muted", width=1.2)
    tag(c, x - 0.26, y + 0.25, "R", s=0.22)
    tag(c, x + 0.26, y + 0.25, "r", s=0.22)


def square2(c, x, y):
    c.segment((x, y - 0.3), (x, y + 0.3), color="ink", width=0.9)
    c.segment((x - 0.3, y), (x + 0.3, y), color="ink", width=0.9)
    c.segment((x - 0.3, y - 0.3), (x - 0.3, y + 0.3), color="ink", width=0.9)
    c.segment((x + 0.3, y - 0.3), (x + 0.3, y + 0.3), color="ink", width=0.9)
    c.segment((x - 0.3, y - 0.3), (x + 0.3, y - 0.3), color="ink", width=0.9)
    c.segment((x - 0.3, y + 0.3), (x + 0.3, y + 0.3), color="ink", width=0.9)


def unknown_cross(c, x, y):
    c.text((x - 0.4, y + 0.35), "?", pos="center", size="normalsize")
    round_seed(c, x - 0.4, y - 0.02, r=0.17, fill=tint("accent", 0.5))
    c.text((x, y), "x", pos="center", size="footnotesize", color="mutedtext")
    wrinkled_seed(c, x + 0.4, y - 0.02, r=0.17)


def square4(c, x, y):
    for k in range(5):
        g = -0.34 + 0.17 * k
        c.segment((x + g, y - 0.34), (x + g, y + 0.34), color="ink", width=0.7)
        c.segment((x - 0.34, y + g), (x + 0.34, y + g), color="ink", width=0.7)


STOPS = [
    (1.0, peas, ["Mendel's", "peas"]),
    (3.0, vanish_return, ["Dominant and", "recessive"]),
    (5.0, carrier, ["Two factors", "in each plant"]),
    (7.0, square2, ["The law of", "segregation"]),
    (9.0, unknown_cross, ["The test", "cross"]),
    (11.0, square4, ["Two traits", "at once"]),
]


@figure("g1-02-chapter-map", size=(w(0.9), 2.5), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. Mendel's peas: a pod of seeds. Dominant and"
            " recessive: a round seed and a wrinkled seed, one vanishing and returning. Two factors in each plant: a"
            " plant carrying a pair of tags R and r. The law of segregation: a two by two Punnett square. The test"
            " cross: a question mark over a seed beside a wrinkled seed. Two traits at once: a four by four square. The"
            " path runs from the counts to the tools that predict a cross.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.2 - 0.42 * k), line, pos="below", size="footnotesize")
    c.brace((11.9, -1.45), (6.1, -1.45), "the two tools", math=False)
