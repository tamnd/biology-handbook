"""E4, Chapter 4, fig:e4-04-chapter-map (index.md). The seven sections of the chapter and how they hang together."""

import numpy as np

from _e4_04 import BRASS, CODE, GAS, QUARTZ, RUST, cube, curve, oval, pair, rect, ring8, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1


def sand(c, x, y):
    for dx, dy, a, t in ((-0.13, 0.07, 0.13, 20), (0.13, -0.1, 0.14, -30), (-0.12, -0.16, 0.1, 50), (0.14, 0.17, 0.1, 10)):
        c.polygon(oval(x + dx, y + dy, a, 0.75 * a, turn=t, n=9), fill=QUARTZ, color="muted", width=0.6)
    for dx, dy in ((0.02, 0.04), (0.0, -0.21), (0.0, 0.21)):
        cube(c, x + dx, y + dy, 0.05, soft=1.0, width=0.5)


def iron(c, x, y):
    for k in range(5):
        c.polygon(rect(x - 0.25, y - 0.24 + 0.1 * k, x + 0.25, y - 0.14 + 0.1 * k), fill=RUST if k % 2 == 0 else tint("muted", 0.75), color="ink", width=0.5)


def makers(c, x, y):
    pair(c, x - 0.06, y + 0.09, 0.09, turn=20)
    pair(c, x + 0.07, y - 0.13, 0.09, turn=-15)


def wait(c, x, y):
    c.path([(x - 0.25, y + 0.16), (x - 0.21, y - 0.1), (x - 0.13, y - 0.17), (x + 0.13, y - 0.17), (x + 0.21, y - 0.1), (x + 0.25, y + 0.16)], color="ink", width=1.8)
    c.polygon(rect(x - 0.17, y - 0.14, x + 0.17, y - 0.08), fill=GAS, color=None)
    c.arrow((x + 0.05, y - 0.17), (x + 0.05, y - 0.32), color="plastid", width=1.2)


def band(c, x, y):
    top = curve([(x - 0.28, y - 0.1), (x - 0.1, y - 0.08), (x + 0.02, y + 0.12), (x + 0.2, y + 0.16), (x + 0.28, y + 0.24)])
    low = curve([(x - 0.28, y - 0.24), (x - 0.1, y - 0.22), (x + 0.02, y - 0.1), (x + 0.2, y - 0.02), (x + 0.28, y + 0.18)])
    c.polygon(np.concatenate([top, low[::-1]]), fill=GAS, color="plastid", width=0.8)
    c.path([(x - 0.3, y + 0.28), (x - 0.3, y - 0.28), (x + 0.32, y - 0.28)], color="ink", width=0.8)


def cell(c, x, y):
    c.polygon(oval(x, y, 0.26, 0.19), fill=tint("rna", 0.75), color="ink", width=1.0)
    c.polygon(oval(x + 0.05, y - 0.01, 0.1, 0.075), fill=tint("dna", 0.6), color="dna", width=0.6)
    for dx, dy in ((-0.38, 0.12), (-0.36, -0.08)):
        for s in (-0.028, 0.028):
            c.circle((x + dx + s, y + dy), 0.036, fill=GAS, color="plastid", width=0.5, n=20)


BOXES = [            # the left foot, the size, the drawing, the words
    (0.04, 2.14, 1.4, 0.76, sand, ["1~River", "sand"]),
    (0.04, 1.17, 1.4, 0.76, lambda c, x, y: ring8(c, x, y, 0.19, 0.8), ["2~Sulfur"]),
    (0.04, 0.2, 1.4, 0.76, iron, ["3~Banded", "iron"]),
    (1.8, 2.14, 1.5, 0.76, makers, ["4~The", "makers"]),
    (1.8, 1.17, 1.5, 0.76, band, ["6~How much", "and when"]),
    (1.8, 0.2, 1.5, 0.76, wait, ["5~The long", "wait"]),
    (3.66, 1.17, 1.6, 0.76, cell, ["7~Living", "with oxygen"]),
]


@figure("e4-04-chapter-map", size=(W, H - 0.14), aspect="equal",
        alt="Seven boxes. On the left: 1 river sand, 2 sulfur, 3 banded iron, with arrows to a box in the middle, 6 how much and when. Above it stands 4 the makers and below it 5 the long wait,"
            " each with an arrow to the middle. From there an arrow leads right to box 7, living with oxygen.")
def chapter_map(c):
    c.view(0, W, 0.14, H)
    for k, (x, y, a, b, draw, words) in enumerate(BOXES):
        c.rounded_rect(x, y, x + a, y + b, 0.08, fill=tint("plastid", 0.86) if k == 4 else "white", color="ink", width=1.0)
        cx = x + (0.36 if k < 6 else 0.48)
        draw(c, cx, y + b / 2)
        say(c, x + (0.68 if k < 6 else 0.8), y + b / 2 + (0.0825 if len(words) == 2 else 0), words, pos="right", gap=0)
    y = 1.55
    c.arrow((1.48, y), (1.75, y), width=1.2)
    c.arrow((1.48, 2.26), (1.75, 1.88), width=1.2)
    c.arrow((1.48, 0.84), (1.75, 1.22), width=1.2)
    c.arrow((2.55, 2.1), (2.55, 1.98), width=1.2)
    c.arrow((2.55, 1.0), (2.55, 1.12), width=1.2)
    c.arrow((3.34, y), (3.61, y), width=1.2)
    say(c, 0.74, 3.0, "three witnesses", color="mutedtext")
