"""F7, Chapter 4, fig:f7-04-chapter-map. The six sections in three rows."""

from _f7_04 import CODE, PAPER, SHADE, bottle, box, card, door, glove, inch, lines, tube  # noqa: F401
from bhb.figlib import figure

W, H = 1.72, 1.02


def way_in(c, x, y):
    door(c, x - 0.3, y - 0.31, 0.36, 0.62)
    for k in range(3):
        box(c, x + 0.16, y + 0.15 - 0.2 * k, x + 0.32, y + 0.29 - 0.2 * k, fill=PAPER, width=0.7)


def one_bottle(c, x, y):
    bottle(c, x, y - 0.31, 0.8)


def last(c, x, y):
    glove(c, x, y - 0.31, 1.08)


def nested(c, x, y):
    for k, r in enumerate((0.31, 0.235, 0.16, 0.085)):
        box(c, x - 1.35 * r, y - r, x + 1.35 * r, y + r, fill=("white", "white", "white", SHADE)[k], width=0.9)


def one_tube(c, x, y):
    tube(c, x, y - 0.32, 0.67)


def page(c, x, y):
    box(c, x - 0.24, y - 0.31, x + 0.24, y + 0.31, fill=PAPER)
    for k in range(5):
        c.segment((x - 0.17, y + 0.2 - 0.1 * k), (x + (0.17, 0.12, 0.17, 0.08, 0.15)[k], y + 0.2 - 0.1 * k), color="muted", width=1.1)
    c.segment((x - 0.17, y - 0.0), (x + 0.0, y - 0.0), color="accent", width=1.6)


ROWS = [
    ("Decide", [("1", "the door", way_in), ("2", "hazard and risk", one_bottle)]),
    ("Protect", [("3", "gloves last", last), ("4", "four rooms", nested)]),
    ("Be correct", [("5", "whose sample?", one_tube), ("6", "a clear page", page)]),
]


@figure(
    "f7-04-chapter-map",
    size=(5.29, 3.6),
    alt=(
        "A map with six numbered boxes in three rows. Decide: 1 the door, with a door and signs, and 2 hazard and risk, "
        "with a bottle. Protect: 3 gloves last, with a glove, and 4 four rooms, with four nested frames. Be correct: 5 "
        "whose sample, with a tube with a label, and 6 a clear page, with a written page. Arrows lead from the first row "
        "to the second and from the second to the third."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.22
        c.text((0, y), r"\textbf{" + title + "}", pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 2.12 + i * 1.98
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.13, y + H / 2 - 0.14), r"\textbf{" + n + "}")
            icon(c, x, y + 0.13)
            c.text((x, y - H / 2 + 0.12), r"\strut " + words)
        if k < 2:
            for x in (2.12, 4.1):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.22 + H / 2 + 0.03), color="muted", width=1.2)
