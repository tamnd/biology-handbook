"""G1, Chapter 5, fig:chapter-map. The path of the chapter: six stops, from what dominance really means to the reasons

a genotype does not always give the expected phenotype. Not to scale.
"""

from _g1_05 import CODE, PINK, RED, WHITE, blood_cell, mouse, petal_flower, tag, w  # noqa: F401
from bhb.figlib import figure, tint


def one_shows(c, x, y):
    c.circle((x - 0.4, y + 0.02), 0.14, color="ink", width=1.0, fill="accent")
    c.circle((x - 0.08, y + 0.02), 0.14, color="ink", width=1.0, fill="white")
    petal_flower(c, x + 0.4, y + 0.02, r=0.2, fill=RED)


def in_between(c, x, y):
    petal_flower(c, x - 0.55, y + 0.05, r=0.15, fill=RED)
    petal_flower(c, x - 0.05, y + 0.05, r=0.15, fill=WHITE)
    c.arrow((x + 0.24, y + 0.05), (x + 0.44, y + 0.05), color="muted", width=0.8)
    petal_flower(c, x + 0.7, y + 0.05, r=0.15, fill=PINK)


def two_antigens(c, x, y):
    blood_cell(c, x - 0.27, y + 0.02, r=0.2, a=True)
    blood_cell(c, x + 0.27, y + 0.02, r=0.2, b=True)


def ratio_mouse(c, x, y):
    mouse(c, x - 0.12, y, s=0.32, fill=tint("accent", 0.5))
    c.text((x + 0.35, y), "2:1", pos="right", size="footnotesize", math=False)


def one_gene_many(c, x, y):
    tag(c, x - 0.35, y, s=0.2)
    for dy in (0.32, 0.0, -0.32):
        c.arrow((x, y), (x + 0.55, y + dy), color="muted", width=0.8)


def not_shown(c, x, y):
    for k, fill in enumerate([RED, "white", RED, "white"]):
        petal_flower(c, x - 0.66 + 0.44 * k, y, r=0.13, fill=fill)


STOPS = [
    (1.0, one_shows, ["What", "dominance", "is"]),
    (3.0, in_between, ["The", "in-between", "heterozygote"]),
    (5.0, two_antigens, ["Blood groups", "and", "codominance"]),
    (7.0, ratio_mouse, ["The mouse", "that gives", "two to one"]),
    (9.0, one_gene_many, ["One gene,", "many effects"]),
    (11.0, not_shown, ["When a", "genotype does", "not show"]),
]


@figure("g1-05-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops, left to right, each with a small icon. What dominance is: two alleles, one filled"
            " and one open, beside a red flower. The in-between heterozygote: a red and a white flower giving a pink"
            " one. Blood groups and codominance: two red cells, one with the A marker and one with the B marker. The"
            " mouse that gives two to one: a mouse and the ratio two to one. One gene, many effects: one tag with"
            " three arrows fanning out. When a genotype does not show: a row of four flowers, two coloured and two"
            " open, from the same alleles.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.7)
        for k, line in enumerate(title):
            c.text((x, -0.16 - 0.42 * k), line, pos="below", size="footnotesize")
