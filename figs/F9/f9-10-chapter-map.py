"""F9, Chapter 10, fig:chapter-map. The six stops of the chapter: four about people, two about answers. Not to scale."""

from _f9_10 import CODE, box, dish, w  # noqa: F401
from bhb.figlib import figure


def three_icon(c, x, y):
    for dx in (-0.55, 0.0, 0.55):
        box(c, x + dx - 0.2, y - 0.2, x + dx + 0.2, y + 0.2, width=1.0)


def forty_icon(c, x, y):
    c.segment((x - 0.75, y), (x + 0.75, y), color="ink", width=1.0)
    for k in range(40):
        px = x - 0.75 + 1.5 * k / 39
        c.segment((px, y - 0.12), (px, y + (0.3 if k % 10 == 0 else 0.12)), color="ink", width=0.5)


def folder_icon(c, x, y):
    c.path([(x - 0.55, y - 0.38), (x + 0.55, y - 0.38), (x + 0.55, y + 0.3), (x - 0.05, y + 0.3),
            (x - 0.15, y + 0.43), (x - 0.55, y + 0.43)], closed=True, color="ink", width=1.0)
    for k in range(3):
        c.segment((x - 0.35, y + 0.1 - 0.16 * k), (x + 0.35, y + 0.1 - 0.16 * k), color="muted", width=0.8)


def dish_icon(c, x, y):
    dish(c, x, y, r=0.45)


def letter_icon(c, x, y):
    box(c, x - 0.6, y - 0.36, x + 0.6, y + 0.36, width=1.0)
    c.path([(x - 0.6, y + 0.36), (x, y - 0.05), (x + 0.6, y + 0.36)], color="ink", width=1.0)


def rules_icon(c, x, y):
    box(c, x - 0.42, y - 0.48, x + 0.42, y + 0.48, width=1.0)
    for k in range(4):
        c.point((x - 0.27, y + 0.3 - 0.2 * k), color="ink", r=1.1)
        c.segment((x - 0.14, y + 0.3 - 0.2 * k), (x + 0.3, y + 0.3 - 0.2 * k), color="muted", width=0.8)


STOPS = [
    (1.0, three_icon, ["Three", "women in", "Alabama"]),
    (3.0, forty_icon, ["Forty years", "in Macon", "County"]),
    (5.0, folder_icon, ["Guatemala"]),
    (7.0, dish_icon, ["The cells of", "Henrietta", "Lacks"]),
    (9.0, letter_icon, ["The people", "who spoke", "up"]),
    (11.0, rules_icon, ["Rules", "written", "after harm"]),
]


@figure("f9-10-chapter-map", size=(w(0.9), 2.6), aspect="equal",
        alt="A path with six stops from left to right, each with a small icon and a title. Three women in Alabama: "
            "three plain boxes. Forty years in Macon County: a line with forty small marks. Guatemala: a folder of "
            "papers. The cells of Henrietta Lacks: a round dish with dots. The people who spoke up: a letter. Rules "
            "written after harm: a page with numbered lines. A bracket over the first four reads: people. A bracket "
            "over the last two reads: answers.")
def chapter_map(c):
    c.path([(0.2, 0), (12.0, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        icon(c, x, 0.75)
        for k, line in enumerate(title):
            c.text((x, -0.18 - 0.42 * k), line, pos="below", size="footnotesize")
    c.brace((0.2, 1.5), (7.8, 1.5), "people", math=False)
    c.brace((8.2, 1.5), (11.8, 1.5), "answers", math=False)
