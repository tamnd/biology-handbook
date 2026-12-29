"""F7, Chapter 7, fig:f7-07-chapter-map. The seven stops of the chapter in three rows."""

import numpy as np
from _f7_07 import CODE, DARK, PALE, SHADE, card, coated, fall, glow, inch, lines, stain, wave  # noqa: F401
from bhb.figlib import figure

W, H = 1.36, 0.98


def net(c, x, y):
    for i in range(7):
        for j in range(4):
            c.circle((x - 0.42 + 0.14 * i, y - 0.2 + 0.14 * j), 0.02, fill=SHADE, color=None)
    c.path(wave(x - 0.4, y + 0.0, 0.8, 0.045, 0.28), color="dna", width=2.0)


def small(c, x, y, lanes, dark=True, wide=0.18):
    n = len(lanes)
    c.rounded_rect(x - n * wide / 2 - 0.03, y - 0.26, x + n * wide / 2 + 0.03, y + 0.27, 0.02, fill=DARK if dark else PALE, color="ink", width=0.8)
    for k, bands in enumerate(lanes):
        for d in bands:
            (glow if dark else stain)(c, x + (k - (n - 1) / 2) * wide, y + d, 0.95, 0.78 * min(wide, 0.18), 0.05)


def ladder(c, x, y):
    small(c, x, y, [(0.18, 0.1, 0.03, -0.05, -0.18), ()], wide=0.3)


def unknown(c, x, y):
    small(c, x, y, [(0.18, 0.1, 0.03, -0.05, -0.18), (-0.01,)], wide=0.3)


def coat(c, x, y):
    coated(c, x - 0.42, y + 0.1, 0.84, 2.0)
    coated(c, x - 0.42, y - 0.15, 0.36, 2.0, "series3")


def wrong(c, x, y):
    small(c, x, y, [(0.18, 0.05, -0.05, -0.18), (0.1,)], dark=False, wide=0.3)
    c.segment((x + 0.04, y - 0.1), (x + 0.26, y - 0.1), color="series2", width=1.1, dash="dashed")


def lanes(c, x, y):
    small(c, x + 0.03, y, [(0.18, 0.1, 0.03, -0.05, -0.18), (), (0.08,), (-0.04,), (-0.04,), (-0.04,)], wide=0.14)


def sizes(c, x, y):
    for k, long in enumerate((0.12, 0.3, 0.8)):
        c.path(wave(x - 0.4, y + 0.16 - 0.16 * k, long, 0.03, 0.13), color="dna", width=1.8)


ROWS = [
    ("DNA", [("1", "the race", net), ("2", "the ladder", ladder), ("3", "one length", unknown)]),
    ("Proteins", [("4", "the coat", coat), ("5", "wrong place", wrong)]),
    ("The whole|picture", [("6", "lane by lane", lanes), ("7", "other sizes", sizes)]),
]


@figure(
    "f7-07-chapter-map",
    size=(5.32, 3.5),
    alt=(
        "Seven numbered boxes in three rows. DNA: 1 the race, 2 the ladder, 3 one length. Proteins: 4 the coat, 5 wrong place. "
        "The whole picture: 6 lane by lane, 7 other sizes. Each box has a small drawing, and arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.5 + i * 1.43
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
        if k < 2:
            for x in (1.5, 2.93):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
