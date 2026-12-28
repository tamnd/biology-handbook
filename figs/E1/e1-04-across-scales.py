"""E1, Chapter 4, fig:e1-04-across-scales (08-variation-across-scales.md). One idea, new variants, at five levels from
the molecule to the population. Not to scale."""

from _e1_04 import CODE, sheet, tree, w, words  # noqa: F401
from bhb.figlib import figure


def molecule(c, x, y):
    c.segment((x - 0.4, y - 0.85), (x - 0.4, y + 0.85), color="ink", width=1.6)
    c.segment((x + 0.4, y - 0.85), (x + 0.4, y + 0.85), color="ink", width=1.6)
    for i in range(7):
        yy = y - 0.72 + 0.24 * i
        c.segment((x - 0.4, yy), (x + 0.4, yy), color="accent" if i == 4 else "muted", width=2.2 if i == 4 else 1.0)


def rod(c, x, y):
    c.rounded_rect(x - 0.8, y - 0.38, x + 0.8, y + 0.38, 0.37, color="ink", width=1.2)
    c.spline([(x - 0.5, y), (x - 0.25, y + 0.18), (x, y - 0.12), (x + 0.25, y + 0.16), (x + 0.5, y - 0.05)],
             color="muted", width=1.0)
    c.point((x + 0.25, y + 0.16), color="accent", r=2.4)


def culture(c, x, y):
    tree(c, x - 0.95, x + 0.95, y + 0.75, y - 0.75, 3, born=(1, 1), r=0.09)


def person(c, x, y, s, color):
    c.circle((x, y + 0.62 * s), 0.17 * s, color="ink", width=1.0, fill=color)
    c.polygon([(x - 0.24 * s, y - 0.4 * s), (x + 0.24 * s, y - 0.4 * s), (x + 0.12 * s, y + 0.38 * s),
               (x - 0.12 * s, y + 0.38 * s)], fill=color, color="ink", width=1.0)


def family(c, x, y):
    person(c, x - 0.6, y + 0.05, 1.1, "white")
    person(c, x + 0.6, y + 0.05, 1.1, "white")
    person(c, x, y - 0.17, 0.6, "accent")


def population(c, x, y):
    for px, py in ((0.05, 0.5), (0.55, 0.45), (0.3, 0.05), (0.75, -0.05), (0.05, -0.45), (0.55, -0.5)):
        c.circle((x + px, y + py), 0.17, color="ink", width=1.0, fill="white")
    c.circle((x - 0.8, y), 0.17, color="accent", width=1.0, fill="accent")
    c.arrow((x - 0.6, y), (x + 0.05, y), color="accent", width=1.2)


FRAMES = [
    (molecule, "molecule", ["1 error in", "4500 million", "letters"]),
    (rod, "cell", ["1 division", "in 1000"]),
    (culture, "culture", ["jackpot"]),
    (family, "family", ["70 new in", "each child"]),
    (population, "population", ["new alleles", "from outside"]),
]


@figure("e1-04-across-scales", size=(w(1), 4.9 / 2.54), aspect="equal",
        alt="Five frames in a row, joined by arrows from left to right. Frame 1, the molecule: a short ladder of DNA"
            " with one rung in the accent colour, with the words 1 error in 4500 million letters. Frame 2, the cell: a"
            " rod-shaped cell with one dot, with the words 1 division in 1000. Frame 3, the culture: a family tree"
            " with one branch in the accent colour, with the word jackpot. Frame 4, the family: two adults and a"
            " child, with the words 70 new in each child. Frame 5, the population: a group of circles with one arrow"
            " coming in, with the words new alleles from outside.")
def across_scales(c):
    sheet(c, 13.4, 4.9)
    for i, (icon, name, lines) in enumerate(FRAMES):
        x = 1.2 + 2.75 * i
        c.rounded_rect(x - 1.15, 1.55, x + 1.15, 4.3, 0.1, color="light", width=1.0)
        words(c, x, 4.6, name)
        icon(c, x, 2.92)
        for k, line in enumerate(lines):
            words(c, x, 1.2 - 0.42 * k, line)
        if i:
            c.arrow((x - 1.57, 2.92), (x - 1.18, 2.92), color="ink", width=1.0)
