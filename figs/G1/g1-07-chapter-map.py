"""G1, Chapter 7, fig:chapter-map. The path of the chapter: seven stops, from the one-gene-or-two question through

the complementation test to Benzer's fine mapping of a single gene. A faint line divides the first three stops, which
build and use the complementation test, from the last four, which go inside one gene. Not to scale.
"""

from _g1_07 import CODE, cross_mark, dish, flower, phage, w  # noqa: F401
from bhb.figlib import figure


def ic_two_mutants(c, x, y):
    flower(c, x - 0.32, y, r=0.17, fill="white")
    flower(c, x + 0.32, y, r=0.17, fill="white")
    c.text((x, y + 0.5), "?", pos="center", size="footnotesize")


def ic_test(c, x, y):
    for dy, nx in ((0.17, x - 0.22), (-0.17, x + 0.18)):
        c.rounded_rect(x - 0.4, y + dy - 0.09, x + 0.4, y + dy + 0.09, 0.03, color="ink", width=0.8)
        c.polygon([(nx - 0.08, y + dy + 0.09), (nx + 0.08, y + dy + 0.09), (nx, y + dy - 0.05)],
                  fill="white", color="accent", width=1.0)


def ic_table(c, x, y):
    for k in range(3):
        c.segment((x - 0.3 + 0.3 * k, y - 0.3), (x - 0.3 + 0.3 * k, y + 0.3), color="muted", width=0.7)
        c.segment((x - 0.3, y - 0.3 + 0.3 * k), (x + 0.3, y - 0.3 + 0.3 * k), color="muted", width=0.7)
    for (cx, cy, s) in ((x - 0.17, y + 0.17, "$-$"), (x + 0.17, y + 0.17, "$+$"),
                        (x - 0.17, y - 0.17, "$+$"), (x + 0.17, y - 0.17, "$-$")):
        c.text((cx, cy), s, pos="center", size="footnotesize")


def ic_phage(c, x, y):
    dish(c, x, y - 0.1, 0.3, plaques=[(-0.1, 0.08, 0.06), (0.12, -0.06, 0.05)])
    phage(c, x + 0.02, y + 0.24, s=0.16)


def ic_recomb(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.08, x + 0.4, y + 0.08, 0.03, color="ink", width=0.8)
    c.segment((x - 0.18, y + 0.22), (x + 0.02, y - 0.22), color="muted", width=0.9)
    c.segment((x + 0.02, y + 0.22), (x - 0.18, y - 0.22), color="muted", width=0.9)
    cross_mark(c, x + 0.24, y, s=0.06, color="accent")


def ic_map(c, x, y):
    c.segment((x - 0.4, y), (x + 0.4, y), color="ink", width=1.0)
    for sx in (-0.34, -0.2, -0.08, 0.02, 0.1, 0.22, 0.34):
        c.segment((x + sx, y - 0.1), (x + sx, y + 0.1), color="muted", width=0.7)


def ic_deletion(c, x, y):
    c.segment((x - 0.4, y + 0.22), (x + 0.4, y + 0.22), color="ink", width=1.0)
    for (a, b, dy) in ((-0.4, -0.05, 0.05), (-0.25, 0.2, -0.08), (0.05, 0.4, -0.21)):
        c.segment((x + a, y + dy), (x + b, y + dy), color="muted", width=1.6)


STOPS = [
    (1.0, ic_two_mutants, ["Two mutants,", "one", "question"]),
    (2.9, ic_test, ["The", "complemen-", "tation test"]),
    (4.8, ic_table, ["Reading a", "table"]),
    (6.7, ic_phage, ["Benzer's", "phage"]),
    (8.6, ic_recomb, ["Recombination", "within", "a gene"]),
    (10.5, ic_map, ["The fine-", "structure", "map"]),
    (12.4, ic_deletion, ["Deletion", "mapping"]),
]


@figure("g1-07-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with seven stops, left to right, each with a small icon. Two mutants, one question: two white"
            " flowers with a question mark. The complementation test: two bars in a trans arrangement, one whole and"
            " one broken each. Reading a table: a grid of plus and minus signs. Benzer's phage: a phage on a lawn of"
            " bacteria with clear plaques. Recombination within a gene: one bar with two marks and a crossover. The"
            " fine-structure map: a line of many small ticks. Deletion mapping: bars of different lengths stacked"
            " under a line. A faint line divides the first three stops from the last four.")
def chapter_map(c):
    c.path([(0.4, 0), (13.0, 0)], color="muted", width=1.2, arrow="->")
    c.segment((5.75, -1.5), (5.75, 1.4), color="light", width=0.9)
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.72)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.47 * k), line, pos="below", size="footnotesize")
