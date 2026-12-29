"""F6, Chapter 2, fig:f6-02-two-divisions. The dish and the two divisions of examples/F6/c02seeds and c02share.
The counts are made up. The beans are drawn as signs."""

import math

from _f6_02 import CODE, NEW, cell, code, move, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.7)
SOWN, SPROUTED = 20, 17
assert SPROUTED // SOWN == 0 and SPROUTED / SOWN == 0.85


def bean(c, x, y, turn, root):
    if root:
        c.spline(move([(0.02, 0.05), (0.03, 0.12), (0.1, 0.17), (0.12, 0.22)], x, y, 0.9, turn), color="ink", width=3.0)
        c.spline(move([(0.02, 0.05), (0.03, 0.12), (0.1, 0.17), (0.12, 0.215)], x, y, 0.9, turn), color="white", width=1.7)
    pts = [(0.095 * math.cos(t), 0.068 * math.sin(t)) for t in (2 * math.pi * i / 24 for i in range(24))]
    c.path(move(pts, x, y, 0.9, turn), closed=True, fill=tint("ink", 0.45), color="ink", width=0.8)
    c.segment(*move([(-0.03, 0.045), (0.03, 0.045)], x, y, 0.9, turn), color="white", width=1.1)


@figure("f6-02-two-divisions", size=SIZE, aspect="equal",
        alt="Left, a round dish with 20 beans, 17 with a white root and 3 without. To the right two rows of boxes. In"
            " the upper row the boxes 17 and 20 are square, for whole numbers, and the result is a square box with 0."
            " In the lower row the boxes 17.0 and 20.0 are rounded, for measured numbers, and the result is a rounded"
            " box with 0.85.")
def two(c):
    sheet(c, *SIZE)
    cx, cy = 0.98, 1.35
    c.circle((cx, cy), 0.95, fill="white", color="ink", width=1.3)
    c.circle((cx, cy), 0.89, fill=tint("ink", 0.95), color="muted", width=0.6)
    spots = [(0.0, 0.0)] + [(0.34 * math.cos(t), 0.34 * math.sin(t)) for t in (math.tau * i / 6 + 0.3 for i in range(6))]
    spots += [(0.68 * math.cos(t), 0.68 * math.sin(t)) for t in (math.tau * i / 13 for i in range(13))]
    assert len(spots) == SOWN
    bare = {3, 9, 16}
    assert SOWN - len(bare) == SPROUTED
    ends = []                                                    # each root grows into the widest gap near its bean
    for i, (dx, dy) in enumerate(spots):
        others = [q for q in spots if q != (dx, dy)] + ends

        def room(turn, dx=dx, dy=dy, others=others):
            (u, v), = move([(0.12, 0.2)], dx, dy, 0.9, turn)
            return min([math.dist((u, v), q) for q in others] + [1.35 * (0.89 - math.hypot(u, v))])
        turn = max(((37 * i + 30 * k) % 360 for k in range(12)), key=room)
        bean(c, cx + dx, cy + dy, turn, i not in bare)
        if i not in bare:
            ends += move([(0.03, 0.12), (0.12, 0.2)], dx, dy, 0.9, turn)
    words(c, cx, 0.14, "17 of 20 have a root")
    for y, a, b, r, kind, title, ground in ((1.55, "17", "20", "0", "int", "whole numbers", NEW),
                                            (0.35, "17.0", "20.0", "0.85", "float64", "floating-point numbers", "white")):
        x = 2.25
        rr = 0.0 if kind == "int" else 0.1
        words(c, x - 0.03, y + 0.75, title, pos="right")
        code(c, 5.13, y + 0.75, kind, pos="left")
        c.segment((x, y + 0.62), (5.13, y + 0.62), color="light", width=0.6)
        cell(c, x, y, 0.72, "sprouted", a, r=rr)
        code(c, x + 0.92, y + 0.15, "/")
        cell(c, x + 1.12, y, 0.6, "sown", b, r=rr)
        c.arrow((x + 1.82, y + 0.15), (x + 2.14, y + 0.15), width=1.1)
        cell(c, x + 2.24, y, 0.66, "share", r, fill=ground, r=rr)
