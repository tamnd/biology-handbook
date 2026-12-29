"""F7, Chapter 14, fig:f7-14-chapter-map. The seven sections in three rows."""

import math

from _f7_14 import CODE, PALE, WET, card, inch, letter, lines, plus, say  # noqa: F401
from bhb.figlib import figure, tint

W, H = 5.29, 3.5
BW, BH = 1.12, 0.98


def fly(c, x, y):
    c.path([(x - 0.42, y + 0.06), (x - 0.18, y + 0.06), (x - 0.08, y), (x - 0.18, y - 0.06), (x - 0.42, y - 0.06)], width=1.0)
    for dx, r in ((0.07, 0.085), (0.24, 0.06), (0.37, 0.035)):
        c.circle((x + dx, y), r, fill=WET, color="water", width=0.8)
        if r > 0.05:
            plus(c, x + dx, y, 0.03)


def cut(c, x, y):
    xs = [-0.4, -0.29, -0.18, 0.02, 0.13, 0.24, 0.35]
    for a, b in ((0, 2), (3, 6)):
        c.segment((x + xs[a], y), (x + xs[b], y), width=0.8)
    for k, d in enumerate(xs):
        c.circle((x + d, y), 0.05, fill="accent" if k in (2, 6) else "white", color="ink", width=0.8)
    c.segment((x - 0.08, y + 0.18), (x - 0.08, y - 0.18), color="accent", width=1.2, dash="dashed")


def charges(c, x, y):
    c.segment((x - 0.4, y - 0.18), (x + 0.4, y - 0.18), width=0.8)
    for x0, step in ((-0.33, 0.05), (0.08, 0.1)):
        for k, h in enumerate((0.34, 0.27, 0.13)):
            c.segment((x + x0 + k * step, y - 0.18), (x + x0 + k * step, y - 0.18 + h), color="accent", width=1.3)
    say(c, x - 0.27, y + 0.22, "2+")
    say(c, x + 0.2, y + 0.22, "1+")


def ladder(c, x, y):
    c.segment((x - 0.4, y - 0.18), (x + 0.4, y - 0.18), width=0.8)
    for d, h in ((-0.32, 0.12), (-0.18, 0.2), (0.02, 0.34), (0.14, 0.26), (0.34, 0.3)):
        c.segment((x + d, y - 0.18), (x + d, y - 0.18 + h), color="accent", width=1.4)


def book(c, x, y):
    for s in (-1, 1):
        c.polygon([(x, y - 0.17), (x + 0.36 * s, y - 0.12), (x + 0.36 * s, y + 0.2), (x, y + 0.15)], fill=PALE, color="ink", width=0.9)
        for k in range(3):
            c.segment((x + 0.06 * s, y + 0.07 - 0.08 * k), (x + 0.29 * s, y + 0.1 - 0.08 * k), color="accent" if (s, k) == (1, 1) else "muted", width=1.1)


def mirror(c, x, y):
    for k, a in enumerate("ABC"):
        letter(c, x - 0.38 + 0.12 * k, y, a)
        letter(c, x + 0.14 + 0.12 * k, y, "CBA"[k], color="accent")
    c.segment((x, y - 0.2), (x, y + 0.2), color="muted", width=1.0, dash="dashed")


def scales(c, x, y):
    for d, r in ((-0.33, 0.035), (-0.12, 0.09), (0.21, 0.18)):
        c.circle((x + d, y), r, fill=PALE, color="ink", width=0.9)


ROWS = (
    ("Make it|fly", (("1", "a fine spray", fly), ("2", "one cut", cut))),
    ("Weigh|it", (("3", "charge", charges), ("4", "a ladder", ladder))),
    ("Give it|a name", (("5", "a search", book), ("6", "backwards", mirror), ("7", "other sizes", scales))),
)


@figure(
    "f7-14-chapter-map",
    size=(W, H),
    alt=(
        "A map with seven numbered boxes in three rows. Make it fly: 1 a fine spray, with a needle and three drops, 2 one cut, with a chain of beads cut after a dark bead. "
        "Weigh it: 3 charge, with two groups of peaks named 2+ and 1+, 4 a ladder, with five peaks. Give it a name: 5 a search, with an open book, "
        "6 backwards, with ABC beside CBA, 7 other sizes, with three balls of growing size. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c, W, H)
    for k, (title, stops) in enumerate(ROWS):
        y = 2.97 - k * 1.2
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.5 + i * 1.3
            card(c, x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2)
            c.text((x - BW / 2 + 0.11, y + BH / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.02, y + 0.05)
            c.text((x, y - BH / 2 + 0.14), r"\strut " + words)
        if k < 2:
            c.arrow((1.5, y - BH / 2 - 0.02), (1.5, y - 1.2 + BH / 2 + 0.02), color="muted", width=1.2)
