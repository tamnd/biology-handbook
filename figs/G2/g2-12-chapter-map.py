"""G2, Chapter 12, fig:g2-12-chapter-map. The six teaching sections in three rows."""

from _g2_12 import BASE, PLUM, RNA, blob, card, duplex, flower, inch, leaf, say, worm
from bhb.figlib import figure

W, H = 1.95, 0.8


def petunia(c, x, y):
    flower(c, x - 0.42, y, 0.23, "violet")
    c.arrow((x - 0.12, y), (x + 0.14, y), width=1.0)
    flower(c, x + 0.42, y, 0.23, "white")


def strands(c, x, y):
    duplex(c, x - 0.55, x + 0.55, y, gap=0.14)


def pieces(c, x, y):
    for k in range(3):
        a = x - 0.62 + 0.45 * k
        duplex(c, a, a + 0.3, y - 0.02, gap=0.14, step=0.06)


def wormlet(c, x, y):
    worm(c, x, y, 1.2, 0.13, amp=0.07)


def pairing(c, x, y):
    c.segment((x - 0.75, y - 0.08), (x + 0.75, y - 0.08), color=RNA, width=1.8)
    c.path([(x - 0.35, y + 0.17), (x - 0.12, y + 0.17), (x + 0.02, y + 0.06), (x + 0.36, y + 0.06)], color=RNA, width=1.8)
    for k in range(5):
        c.segment((x + 0.07 + 0.065 * k, y - 0.07), (x + 0.07 + 0.065 * k, y + 0.05), color="ink", width=0.8)


def plant(c, x, y):
    leaf(c, (x - 0.55, y - 0.05), 8, 1.1, 0.4)
    for u, v in ((-0.2, 0.05), (0.0, -0.05), (0.18, 0.09), (-0.05, 0.11)):
        c.circle((x + u, y + v), 0.035, fill=BASE["C"], color="ink", width=0.7)


ROWS = [
    ("The puzzle", [("1", "white petunias", petunia), ("2", "two strands", strands)]),
    ("The way it works", [("3", "short pieces", pieces), ("4", "a worm's gene", wormlet)]),
    ("At work", [("5", "finding a message", pairing), ("6", "in nature", plant)]),
]


@figure(
    "g2-12-chapter-map",
    size=(5.29, 3.35),
    alt=(
        "A map with six numbered boxes in three rows, joined by arrows. The puzzle: 1 white petunias and 2 two strands. The way it works: "
        "3 short pieces and 4 a worm's gene. At work: 5 finding a message and 6 in nature. Each box holds a small drawing of its subject."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.17
        say(c, 0.42, y + H / 2 + 0.13, title, pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.4 + i * 2.5
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.11, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            say(c, x, y - H / 2 + 0.13, words)
        c.arrow((1.4 + W / 2 + 0.04, y), (3.9 - W / 2 - 0.04, y), color="muted", width=1.2)
        if k < 2:
            m = y - H / 2 - 0.19
            c.path([(3.9, y - H / 2 - 0.03), (3.9, m), (2.2, m)], color="muted", width=1.2)
            c.arrow((2.2, m), (2.2, y - 1.17 + H / 2 + 0.03), color="muted", width=1.2)
