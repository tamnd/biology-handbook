"""C1, Chapter 11, fig:opening-plate. The opening plate of Holding on: a block of skin in section, and one pair of
living cells with the four joins down the line where they touch. A drawing of our own, not to scale."""

import numpy as np

from _c1_11 import KERATIN, MATRIX, MEMBRANE, PORE, REACH, small_molecule

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"


@figure("c1-11-opening-plate", size=(5.25, 3.45), aspect="equal",
        alt="On the left, a block of skin in section from the surface down: flat dead scales on top, then living "
            "cells that grow smaller towards the base, then a thin line, then loose tissue with scattered fibres. On "
            "the right, one pair of neighbouring living cells drawn large, with four joins down the line where they "
            "touch: a seal of interlocking strands, two rows of rivets, a round pore that bridges the two insides, "
            "and a foot on the thin line at the base. The four joins are marked seal, hold, share and anchor.")
def opening_plate(c):
    _skin_block(c)
    _pair(c)
    not_to_scale(c, (23.0, -2.4), pos="right")


def _skin_block(c):
    x0, x1 = 0.0, 16.0
    # dead flat scales on top
    for i in range(3):
        y = 30.0 + i * 1.6
        for j in range(5):
            bx = x0 + 0.4 + j * 3.1
            c.polygon([(bx, y), (bx + 3.0, y), (bx + 2.7, y + 1.3), (bx + 0.3, y + 1.3)],
                      fill=tint(MATRIX, 0.72), color="muted", width=0.4)
    c.text((x1 / 2, 36.0), r"\text{dead flat scales}", pos="above", color="mutedtext")
    # living cells, smaller towards the base
    rng = np.random.default_rng(11)
    rows = [(27.0, 3.3), (23.6, 2.9), (20.6, 2.5), (18.0, 2.1), (15.8, 1.8)]
    for cy, r in rows:
        x = x0 + 0.6
        while x < x1 - r:
            c.circle((x + r, cy), r, fill=tint(MEMBRANE, 0.78), color=MEMBRANE, width=0.7)
            c.circle((x + r + rng.uniform(-0.3, 0.3), cy), r * 0.42, fill=tint("dna", 0.55), color=None)
            x += 2 * r + 0.3
    c.text((x1 + 0.3, 22.0), r"\text{living cells}", pos="right", color="ink")
    # the basement membrane: a thin line
    c.segment((x0, 13.6), (x1, 13.6), color=MATRIX, width=2.0)
    c.text((x1 + 0.3, 14.6), r"\text{basement membrane}", pos="right", color=MATRIX)
    # loose tissue with scattered fibres below
    for _ in range(14):
        p = (rng.uniform(x0, x1), rng.uniform(3.0, 12.6))
        a = rng.uniform(0, np.pi)
        d = np.array([np.cos(a), np.sin(a)]) * rng.uniform(1.4, 2.6)
        c.segment((p[0] - d[0], p[1] - d[1]), (p[0] + d[0], p[1] + d[1]), color="muted", width=0.5)
    c.text((x1 / 2, 1.2), r"\text{loose tissue}", pos="center", color="mutedtext")


def _pair(c):
    # two neighbouring cells drawn large, side by side, meeting along a vertical line at x = 32
    xl, xr, mid = 25.5, 38.5, 32.0
    top, base = 34.0, 6.0
    for x0, x1 in ((xl, mid - 0.9), (mid + 0.9, xr)):
        c.rounded_rect(x0, base, x1, top, 1.2, fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=1.0)
    g0, g1 = mid - 0.9, mid + 0.9
    # seal: interlocking strands at the top
    for i in range(4):
        yy = top - 2.0 - i * 1.1
        c.polyline([(g0, yy), (mid, yy + 0.5), (g1, yy)], color=REACH, width=1.3)
        c.polyline([(g0, yy + 0.55), (mid, yy), (g1, yy + 0.55)], color=REACH, width=1.3)
    small_molecule(c, (mid, top - 0.4), r=0.7)
    c.text((xr + 0.4, top - 3.0), r"\text{seal}", pos="right", color="ink")
    # two rows of rivets: cadherins
    for yy in (top - 9.0, top - 11.0):
        for s in (0, 1):
            c.segment((g0, yy + s * 0.0), (mid - 0.1, yy), color=REACH, width=1.6)
            c.segment((g1, yy), (mid + 0.1, yy), color=REACH, width=1.6)
    c.text((xr + 0.4, top - 10.0), r"\text{hold}", pos="right", color="ink")
    # a round pore that bridges the two insides
    py = top - 17.0
    c.rounded_rect(g0 - 1.0, py - 1.1, g1 + 1.0, py + 1.1, 0.5, fill=tint(PORE, 0.45), color=PORE, width=1.2)
    small_molecule(c, (mid, py), r=0.55)
    c.text((xr + 0.4, py), r"\text{share}", pos="right", color="ink")
    # a foot on the thin line at the base
    c.segment((xl, base - 0.2), (xr, base - 0.2), color=MATRIX, width=2.0)
    for fx in (28.0, 36.0):
        c.segment((fx, base), (fx, base - 0.2), color=KERATIN, width=2.0)
        c.polygon([(fx - 0.9, base), (fx + 0.9, base), (fx + 0.6, base + 1.0), (fx - 0.6, base + 1.0)],
                  fill=tint(REACH, 0.4), color=REACH, width=0.8)
    c.text((xr + 0.4, base - 0.2), r"\text{anchor}", pos="right", color="ink")
