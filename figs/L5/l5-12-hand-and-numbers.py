"""L5, Chapter 12, fig:l5-12-hand-and-numbers (01-where-do-you-throw-the-square.md). Ten squares thrown by hand from one
place and ten placed by random numbers, on one lawn of 30 m by 20 m. An example with made-up numbers; the plants are a
drawing. The squares are drawn twice as wide as they are."""

import numpy as np

from _l5_12 import CODE, GREEN, WOOD, frame, lines, w  # noqa: F401
from bhb.figlib import figure, tint

LONG, DEEP = 30, 20                         # the lawn, in metres
S = 0.081                                   # inches for one metre
X0, Y0 = 0.05, 0.34
HERE = (15.0, 1.0)                          # the thrower stands at the path
DRAW = np.random.default_rng(12)
CORNERS = [(int(DRAW.integers(0, 29)), int(DRAW.integers(0, 19))) for _ in range(10)]      # ten pairs from a computer, as they came
PATCHES = ((4.5, 15.5, 2.3, 34), (24.0, 16.0, 1.6, 20), (25.5, 5.0, 1.4, 14), (3.5, 4.0, 1.3, 12))


def daisies():
    rng = np.random.default_rng(12)
    return [(np.clip(a + p, 0.4, LONG - 0.4), np.clip(b + q, 0.4, DEEP - 0.4)) for a, b, r, n in PATCHES for p, q in rng.normal(0, r * 0.55, (n, 2))]


def throws():
    out = []
    for k, r in enumerate((3.2, 5.6, 2.2, 4.4, 6.1, 2.9, 5.0, 3.0, 6.0, 4.0)):
        q = np.radians(22 + 15 * k)
        out.append((HERE[0] + r * np.cos(q) - 1, HERE[1] + r * np.sin(q)))
    return out


def lawn(c):
    c.polygon([(X0, Y0), (X0 + S * LONG, Y0), (X0 + S * LONG, Y0 + S * DEEP), (X0, Y0 + S * DEEP)], fill=tint(GREEN, 0.8), color="ink", width=0.9)
    for u, v in daisies():
        c.circle((X0 + S * u, Y0 + S * v), 0.022, color="ink", width=0.35, fill="white", n=8)


@figure("l5-12-hand-and-numbers", size=(w(1), 2.45), panels=2, aspect="equal",
        alt="Two plans of the same lawn, 30 m long and 20 m deep, with four patches of daisies near the corners. Panel a,"
            " by hand: ten squares lie close around a person at the middle of the lower edge, none on a daisy. Panel b, by"
            " numbers: ten squares lie scattered over the lawn, and two hold daisies.")
def hand_and_numbers(a, b):
    for c in (a, b):
        c.view(0, 2.55, 0, 2.05)
        lawn(c)
        c.text((X0 + S * LONG / 2, 0.17), "\\strut 30 m", color="mutedtext")
        for x in (X0, X0 + S * LONG):
            c.segment((x, 0.1), (x, 0.24), color="muted", width=0.7)
        c.segment((X0, 0.17), (0.98, 0.17), color="muted", width=0.7)
        c.segment((1.56, 0.17), (X0 + S * LONG, 0.17), color="muted", width=0.7)
    for u, v in throws():
        frame(a, X0 + S * u, Y0 + S * v, 2 * S, width=1.2)
    x, y = X0 + S * HERE[0], Y0 + S * HERE[1]
    a.circle((x, y), 0.055, color="ink", fill="ink", n=16)
    a.caption = "by hand"
    for u, v in CORNERS:
        frame(b, X0 + S * u, Y0 + S * v, 2 * S, width=1.2)
    b.caption = "by numbers"
