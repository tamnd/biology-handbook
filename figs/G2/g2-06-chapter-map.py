"""G2, Chapter 6, fig:g2-06-chapter-map. The seven teaching sections in four rows."""

import numpy as np
from _g2_06 import BASE, CODE, DNA1, EXON, PLUM, RNA, blob, box, card, inch, lines, ring_loop, say  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.5, 0.76


def loops(c, x, y):
    c.path([(x - 0.5, y - 0.1), (x + 0.5, y - 0.1)], color=RNA, width=2.0)
    c.path([(x - 0.5, y - 0.05), (x - 0.02, y - 0.05)], color=DNA1, width=1.4)
    c.path([(x + 0.03, y - 0.05), (x + 0.5, y - 0.05)], color=DNA1, width=1.4)
    c.spline(ring_loop((x - 0.02, y - 0.05), (x + 0.03, y - 0.05), 0.8), color=DNA1, width=1.4)


def cap(c, x, y):
    c.path([(x - 0.35, y), (x + 0.5, y)], color=RNA, width=2.0)
    c.circle((x - 0.35, y), 0.1, fill="ink", color="ink")


def tail(c, x, y):
    c.path([(x - 0.5, y - 0.08), (x + 0.42, y - 0.08)], color=RNA, width=2.0)
    for k in range(4):
        u = x - 0.15 + 0.16 * k
        c.rounded_rect(u - 0.075, y - 0.065, u + 0.075, y + 0.13, 0.015, fill=BASE["A"], color="ink", width=0.6)
        c.text((u, y + 0.032), "A")


def two(c, x, y):
    box(c, x - 0.52, x - 0.3, y - 0.05, 0.16), box(c, x + 0.3, x + 0.52, y - 0.05, 0.16)
    c.path([(x - 0.3, y - 0.05), (x + 0.3, y - 0.05)], color=RNA, width=1.4)
    c.circle((x + 0.12, y - 0.05), 0.05, fill="white", color="ink", width=0.9)
    c.spline([(x + 0.1, y + 0.03), (x - 0.08, y + 0.16), (x - 0.27, y + 0.02)], color="ink", width=1.0, arrow="->")


def machine(c, x, y):
    blob(c, x, y, 0.3, 0.16, fill=PLUM, seed=2)
    c.path([(x - 0.56, y), (x - 0.18, y - 0.05), (x, y + 0.05), (x + 0.18, y - 0.05), (x + 0.56, y)], color=RNA, width=1.8)


def record(c, x, y):
    c.path([(x - 0.5, y), (x + 0.5, y)], width=0.9)
    for a, b in ((0, 142), (272, 495), (1345, 1608)):
        box(c, x - 0.5 + a / 1608, x - 0.5 + b / 1608, y, 0.18, r=0.0)


def several(c, x, y):
    for dy, cols in ((0.09, (EXON, tint("dna", 0.45))), (-0.11, (EXON, tint("protein", 0.45)))):
        box(c, x - 0.35, x, y + dy, 0.15, fill=cols[0], r=0.0)
        box(c, x, x + (0.35 if dy > 0 else 0.25), y + dy, 0.15, fill=cols[1], r=0.0)


ROWS = [
    ("Find", [("1", "loops of DNA", loops)]),
    ("The ends", [("2", "a cap", cap), ("3", "a tail", tail)]),
    ("The middle", [("4", "two steps", two), ("5", "the machine", machine)]),
    ("One gene", [("6", "in the record", record), ("7", "two messages", several)]),
]


@figure(
    "g2-06-chapter-map",
    size=(5.29, 3.6),
    alt=(
        "A map with seven numbered boxes in four rows, joined by arrows from the top to the bottom. Find: 1 loops of DNA. "
        "The ends: 2 a cap and 3 a tail. The middle: 4 two steps and 5 the machine. One gene: 6 in the record and 7 two messages. "
        "Each box holds a small drawing of its subject."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 0.93
        c.text((-0.02, y), r"\strut " + title, pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 2.05 + i * 1.8
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.03, y + 0.08)
            say(c, x, y - H / 2 + 0.13, words)
        if k < 3:
            c.arrow((2.05, y - H / 2 - 0.01), (2.05, y - 0.93 + H / 2 + 0.02), color="muted", width=1.2)
