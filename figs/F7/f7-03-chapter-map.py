"""F7, Chapter 3, fig:f7-03-chapter-map. The six sections in three rows."""

import math

import numpy as np
from _f7_03 import CODE, NIGHT, PALE, SHADE, around, bottle, card, inch, lines, oval  # noqa: F401
from bhb.figlib import figure

W, H = 1.36, 0.98


def flask(c, x, y):
    bottle(c, x, y - 0.06, 0.46)
    c.rounded_rect(x - 0.14, y - 0.17, x + 0.14, y - 0.01, 0.02, fill="white", color="ink", width=0.7)
    c.text((x, y - 0.09), r"\textbf{?}", color="accent")


def curve(c, x, y):
    c.polyline([(x - 0.42, y + 0.25), (x - 0.42, y - 0.22), (x + 0.42, y - 0.22)], width=0.9)
    t = np.linspace(-1, 1, 40)
    c.curve([(x + 0.4 * u, y - 0.19 + 0.4 / (1 + math.exp(-7 * (u - 0.25)))) for u in t], width=1.5)


def bars(c, x, y):
    c.segment((x - 0.44, y - 0.22), (x + 0.44, y - 0.22), width=0.9)
    for dx, h in ((-0.34, 0.24), (-0.22, 0.29), (0.0, 0.42), (0.22, 0.17), (0.34, 0.34)):
        c.rounded_rect(x + dx - 0.045, y - 0.22, x + dx + 0.045, y - 0.22 + h, 0.01, fill=SHADE, color="ink", width=0.7)


def guest(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.24, x + 0.42, y + 0.25, 0.04, fill=NIGHT, color="ink", width=0.8)
    o = (x, y, 0.19, 0.12, 0.3)
    c.polygon(oval(*o), fill="#BFD7FF", color="#BFD7FF", width=0.4)
    for p in around(np.random.default_rng(5), o, 34, 1.2, 1.8):
        c.circle(p, 0.013, n=12, fill="#BFD7FF", color="#BFD7FF", width=0.1)


def fork(c, x, y):
    c.segment((x - 0.42, y), (x - 0.08, y), width=1.5)
    for s in (1, -1):
        c.polyline([(x - 0.08, y), (x + 0.02, y + 0.17 * s), (x + 0.4, y + 0.17 * s)], width=1.5)
    c.point((x + 0.2, y + 0.17), color="accent", r=2.6)


def stack(c, x, y):
    for k in range(4):
        dx, dy = -0.15 + 0.09 * k, 0.09 - 0.05 * k
        c.rounded_rect(x + dx - 0.15, y + dy - 0.19, x + dx + 0.15, y + dy + 0.19, 0.015, fill="white" if k < 3 else SHADE, color="ink", width=0.8)


ROWS = [
    ("The name", [("1", "a wrong label", flask), ("2", "taken over", curve), ("3", "a profile", bars)]),
    ("The change", [("4", "a guest", guest), ("5", "a drift", fork)]),
    ("The record", [("6", "papers", stack)]),
]


@figure(
    "f7-03-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "Six numbered boxes in three rows. The name: 1 a wrong label, 2 taken over, 3 a profile. The change: 4 a "
        "guest, 5 a drift. The record: 6 papers. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        c.text((-0.02, y), title, pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.62 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
        if k < 2:
            c.arrow((1.62, y - H / 2 - 0.03), (1.62, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
