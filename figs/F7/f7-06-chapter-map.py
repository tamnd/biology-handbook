"""F7, Chapter 6, fig:f7-06-chapter-map. The seven sections in three rows."""

import math

import numpy as np
from _f7_06 import BLUE, CODE, GREEN, PALE, RED, card, inch, lines, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.5
BW, BH = 0.98, 0.98


def race(c, x, y):
    for dy, d, col in ((0.14, 0.62, BLUE), (0.0, 0.42, GREEN), (-0.14, 0.22, RED)):
        c.segment((x - 0.36, y + dy), (x + d - 0.36 + 0.02, y + dy), color="muted", width=0.8)
        c.circle((x + d - 0.3, y + dy), 0.055, fill=tint(col, 0.4), color=col, width=0.9)


def plus(c, x, y):
    c.circle((x - 0.13, y), 0.19, fill=PALE, color="ink", width=0.9)
    c.label((x - 0.13, y), "+", pos="center")
    c.circle((x + 0.19, y + 0.03), 0.12, fill="white", color="ink", width=0.9)
    c.label((x + 0.19, y + 0.03), "-", pos="center")


def pore(c, x, y):
    c.circle((x, y), 0.24, fill=PALE, color="ink", width=0.9)
    for a in (20, 92, 164, 236, 308):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        n = np.array([-u[1], u[0]])
        p = np.array([x, y])
        pts = [p + s * u + t * n for s, t in ((0.246, 0.04), (0.1, 0.03), (0.1, -0.03), (0.246, -0.04))]
        c.polygon(pts, fill="white", color=None)
        c.path(pts, width=0.7)
    c.circle((x + 0.17 * math.cos(math.radians(20)), y + 0.17 * math.sin(math.radians(20))), 0.028, fill=tint(RED, 0.3), color=RED, width=0.7)
    c.circle((x - 0.36, y - 0.1), 0.07, fill=tint(GREEN, 0.4), color=GREEN, width=0.9)


def hook(c, x, y):
    c.circle((x - 0.24, y), 0.15, fill=PALE, color="ink", width=0.9)
    c.segment((x - 0.09, y), (x + 0.08, y), width=1.2)
    c.circle((x + 0.1, y), 0.04, fill="ink", color="ink")
    t = np.linspace(math.radians(155), math.radians(-155), 40)
    r, m = 0.15, (x + 0.24, y)
    outer = [(m[0] + r * math.cos(a), m[1] + r * math.sin(a)) for a in t]
    c.path([*outer, (x + 0.16, y - 0.05), (x + 0.16, y + 0.05)], closed=True, fill=tint("muted", 0.6), width=0.9)


def tail(c, x, y):
    c.circle((x - 0.28, y), 0.12, fill=tint(GREEN, 0.45), color=GREEN, width=0.9)
    for k in range(6):
        c.circle((x - 0.12 + 0.092 * k, y + 0.03 * (-1) ** k), 0.044, fill="white", color="ink", width=0.8)


def peaks(c, x, y):
    t = np.linspace(-0.4, 0.4, 80)
    for m, col, dash in ((-0.1, BLUE, "solid"), (0.12, RED, "dashed")):
        c.path([(x + u, y - 0.18 + 0.4 * math.exp(-0.5 * ((u - m) / 0.075) ** 2)) for u in t], color=col, width=1.3, dash=dash)
    c.segment((x - 0.42, y - 0.18), (x + 0.42, y - 0.18), width=0.8)


def ladder(c, x, y):
    for k, (w, h) in enumerate(((0.05, 0.16), (0.09, 0.28), (0.15, 0.42))):
        c.rounded_rect(x - 0.3 + 0.25 * k - w / 2, y - 0.2, x - 0.3 + 0.25 * k + w / 2, y - 0.2 + h, 0.02, fill=PALE, color="ink", width=0.9)


ROWS = (
    ("The idea", (("1", "a race", race),)),
    ("Reasons|to stay", (("2", "charge", plus), ("3", "size", pore), ("4", "a hook", hook), ("5", "a tail", tail))),
    ("Good|enough?", (("6", "two peaks", peaks), ("7", "other sizes", ladder))),
)


@figure(
    "f7-06-chapter-map",
    size=(W, H),
    alt=(
        "A map with seven numbered boxes in three rows. The idea: 1 a race, with three coloured balls at different distances. Reasons to stay: 2 charge, with a plus bead and a "
        "minus ball, 3 size, with a bead full of pores, 4 a hook, with a bead that holds a notched ball, 5 a tail, with six small balls on a green ball. "
        "Good enough: 6 two peaks, with two curves that overlap, 7 other sizes, with three columns of growing size. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c, W, H)
    for k, (title, stops) in enumerate(ROWS):
        y = 2.97 - k * 1.2
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.4 + i * 1.13
            card(c, x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2)
            c.text((x - BW / 2 + 0.11, y + BH / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.02, y + 0.06)
            c.text((x, y - BH / 2 + 0.14), r"\strut " + words)
        if k < 2:
            c.arrow((1.4, y - BH / 2 - 0.02), (1.4, y - 1.2 + BH / 2 + 0.02), color="muted", width=1.2)
