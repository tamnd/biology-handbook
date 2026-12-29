"""F7, Chapter 12, fig:f7-12-chapter-map. The six sections in four rows."""

from _f7_12 import BLUE, CODE, WARN, card, cell, check, cross, dish, gene, inch, lines, rod  # noqa: F401
from bhb.figlib import figure


W, H, STEP = 2.06, 0.74, 0.9


def ask(c, x, y):
    rod(c, x - 0.4, x + 0.4, y)
    c.rounded_rect(x - 0.13, y - 0.08, x + 0.13, y + 0.08, 0.01, fill="white", color="series2", width=1.0, dash="dashed")
    c.text((x, y + 0.2), "?", color="series2")


def cut(c, x, y):
    rod(c, x - 0.35, x + 0.35, y - 0.1)
    gene(c, x - 0.13, x + 0.13, y - 0.1, 0.13, WARN)
    gene(c, x - 0.13, x + 0.13, y + 0.16, 0.13)
    c.arrow((x + 0.22, y + 0.02), (x + 0.22, y + 0.2), color="muted", width=1.0)


def down(c, x, y):
    c.rounded_rect(x - 0.24, y - 0.24, x - 0.06, y + 0.24, 0.01, fill="series1", color=None)
    c.rounded_rect(x + 0.1, y - 0.24, x + 0.28, y - 0.135, 0.01, fill="series1", color=None)
    c.segment((x - 0.34, y - 0.24), (x + 0.38, y - 0.24), width=0.9)


def back(c, x, y):
    cell(c, x, y, False, "full", 0.74, 0.54)


def wrong(c, x, y):
    rod(c, x - 0.38, x + 0.38, y - 0.08)
    gene(c, x - 0.28, x - 0.06, y - 0.08, 0.13)
    gene(c, x + 0.08, x + 0.3, y - 0.08, 0.13, BLUE)
    cross(c, x + 0.19, y + 0.15, 0.07)
    check(c, x - 0.17, y + 0.15, 0.07)


ROWS = [
    ("Ask", [("1", "what a|loss says", ask)]),
    ("Take|away", [("2", "cut out", cut), ("3", "turn down", down)]),
    ("Test", [("4", "put it back", back), ("5", "the wrong|gene", wrong)]),
]


@figure(
    "f7-12-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with six numbered boxes in four rows. Ask, a wide box: 1 what a loss says. Take away: 2 cut out, 3 "
        "turn down. Test: 4 put it back, 5 the wrong gene. All together, a wide box: 6 two methods, two answers."
    ))
def chapter_map(c):
    inch(c)
    full = 2 * W + 0.12
    for k, (title, stops) in enumerate(ROWS):
        y = -k * STEP
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            wide = full if len(stops) == 1 else W
            x0 = 0.95 + i * (W + 0.12)
            card(c, x0, y - H / 2, x0 + wide, y + H / 2)
            c.text((x0 + 0.12, y + H / 2 - 0.14), r"\textbf{" + n + "}")
            icon(c, x0 + 0.62 + (0.5 if wide > W else 0), y)
            lines(c, (x0 + 1.12 + (0.6 if wide > W else 0), y), words, pos="right", align="left", gap=0)
            for a in (x0 + W / 2,) if wide == W else (x0 + W / 2, x0 + W / 2 + W + 0.12):
                c.arrow((a, y - H / 2 - 0.02), (a, y - STEP + H / 2 + 0.02), color="muted", width=1.2)
    y = -3 * STEP
    lines(c, (-0.02, y), "All|together", pos="right", align="left", gap=0)
    card(c, 0.95, y - H / 2, 0.95 + full, y + H / 2)
    c.text((1.07, y + H / 2 - 0.14), r"\textbf{6}")
    dish(c, 1.62, y, 0.29, 26, 1, dot=0.028)
    dish(c, 2.3, y, 0.29, 5, 2, dot=0.028)
    lines(c, (2.72, y), "two methods,|two answers", pos="right", align="left", gap=0)
