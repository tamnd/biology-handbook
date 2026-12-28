"""L5, Chapter 2, fig:l5-02-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_02 import BLUE, BROWN, CODE, PAPER, RED, lines, scrawl, sparrow, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def small(c, x, y, a=0.17, b=0.23):
    c.polygon([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)], fill=PAPER, color="ink", width=0.8)


def stranger(c, x, y):
    small(c, x, y)
    scrawl(c, x - 0.12, x + 0.12, y + 0.14, 4, step=0.07)


def head(c, x, y):
    small(c, x, y)
    for k in range(6):
        c.segment((x - 0.12, y + 0.18 - 0.04 * k), (x + 0.12, y + 0.18 - 0.04 * k), color="accent", width=1.1)
    c.segment((x - 0.17, y - 0.06), (x + 0.17, y - 0.06), color="muted", width=0.6)


def halves(c, x, y):
    small(c, x, y, 0.22)
    c.segment((x + 0.04, y - 0.23), (x + 0.04, y + 0.23), color=RED, width=1.3)
    sparrow(c, x - 0.09, y - 0.1, 0.2)
    c.text((x + 0.13, y), "\\textbf{?}", color="accent")


def nought(c, x, y):
    c.polygon([(x - 0.16, y - 0.16), (x + 0.16, y - 0.16), (x + 0.16, y + 0.16), (x - 0.16, y + 0.16)], fill="white", color="ink", width=0.9)
    c.text((x, y), "\\textbf{0}", color="accent")


def rain(c, x, y):
    small(c, x, y - 0.03, 0.17, 0.2)
    for a, b in ((-0.23, 0.2), (-0.08, 0.26), (0.08, 0.22), (0.22, 0.24), (-0.05, 0.05), (0.1, -0.02), (0.24, 0.0), (-0.24, -0.02)):
        c.segment((x + a, y + b), (x + a - 0.03, y + b - 0.09), color=BLUE, width=1.2)


def table(c, x, y):
    for k in range(5):
        c.segment((x - 0.23, y - 0.18 + 0.09 * k), (x + 0.23, y - 0.18 + 0.09 * k), color="ink", width=0.7)
    for k in range(4):
        c.segment((x - 0.23 + 0.46 * k / 3, y - 0.18), (x - 0.23 + 0.46 * k / 3, y + 0.18), color="ink", width=0.7)


def window(c, x, y):
    c.polygon([(x - 0.2, y - 0.2), (x + 0.2, y - 0.2), (x + 0.2, y + 0.2), (x - 0.2, y + 0.2)], fill=tint(BLUE, 0.8), color="ink", width=1.0)
    c.segment((x, y - 0.2), (x, y + 0.2), color="ink", width=0.9)
    c.segment((x - 0.2, y), (x + 0.2, y), color="ink", width=0.9)


def century(c, x, y):
    c.polygon([(x - 0.27, y - 0.18), (x - 0.12, y + 0.08), (x - 0.03, y - 0.04), (x + 0.1, y + 0.21), (x + 0.27, y - 0.18)], fill=tint(BROWN, 0.6),
              color="ink", width=0.8)
    c.path([(x - 0.02, y - 0.13), (x + 0.1, y + 0.09)], color="accent", width=1.4, arrow="->")


STOPS = [(0.65, 2.5, stranger, ["A page for", "a stranger"]), (1.95, 2.5, head, ["Six lines", "first"]), (3.25, 2.5, halves, ["Seen and", "guessed"]),
         (4.55, 2.5, nought, ["The count", "and the zero"]), (0.65, 0.85, rain, ["Rain", "and hurry"]), (1.95, 0.85, table, ["From page", "to table"]),
         (3.25, 0.85, window, ["Thirty", "mornings"]), (4.55, 0.85, century, ["Across", "a century"])]


@figure("l5-02-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows. Under the heading what goes on the page: 1, a page for a"
            " stranger; 2, six lines first; 3, seen and guessed; 4, the count and the zero. Under the heading how the page lives on: 5,"
            " rain and hurry; 6, from page to table; 7, thirty mornings; 8, across a century.")
def chapter_map(c):
    c.view(0, W, 0, H)
    c.text((0.05, 3.33), "\\strut what goes on the page", pos="right", color="accent")
    c.text((0.05, 1.63), "\\strut how the page lives on", pos="right", color="accent")
    for row in (STOPS[:4], STOPS[4:]):
        for p, q in zip(row, row[1:]):
            c.path([(p[0] + R + 0.05, p[1]), (q[0] - R - 0.05, q[1])], color="accent", width=1.2, arrow="->")
    for k, (x, y, draw, words) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", fill="white", width=0.9, n=50)
        draw(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{words[0]}", words[1]])
