"""A1, Chapter 1, fig:a1-01-wilson-strip (02-cells-that-hold-together.md). What Wilson saw after he had pressed a sponge
through cloth, in the four steps of mech:a1-01-sieve. Our own drawing; the cells are much too large."""

import numpy as np

from _a1_01 import CODE, RED, cell, packed, room, tube, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a1-01-sieve

W, H = 2.55, 1.6
X0, X1, FLOOR = 0.3, 2.25, 0.22


def dish(c):
    """A glass dish with sea water, from the side."""
    c.polygon([(X0, FLOOR), (X1, FLOOR), (X1, 0.98), (X0, 0.98)], fill=tint("water", 0.86), color=None)
    c.path([(X0, 1.12), (X0, FLOOR), (X1, FLOOR), (X1, 1.12)], color="muted", width=1.2)
    c.segment((X0, 0.98), (X1, 0.98), color=tint("water", 0.3), width=0.8)


def armed(c, x, y, r, seed):
    """A cell with short arms, as it creeps."""
    t = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    rad = r * (1 + 0.32 * np.maximum(0, np.cos(4 * t + seed)) ** 2)
    c.polygon(np.stack([x + rad * np.cos(t), y + rad * np.sin(t)], axis=1), fill=tint(RED, 0.55), color=tint(RED, 0.05), width=0.6)
    c.circle((x, y), 0.3 * r, color=None, fill=tint(RED, 0.05), n=12)


@figure("a1-01-wilson-strip", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four panels with a dish. Loose cells fall from a cloth bag; the cells lie in four clusters; one flat sheet covers the"
            " floor; the sheet is thicker and has two round rooms and an opening with an arrow upwards.")
def wilson(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
        dish(c)
    a.polygon([(1.2, 1.44), (1.12, 1.58), (1.43, 1.58), (1.35, 1.44)], fill=tint("ink", 0.8), color="ink", width=0.8)
    a.spline([(1.2, 1.45), (0.99, 1.34), (0.99, 1.2), (1.13, 1.1), (1.42, 1.1), (1.56, 1.2), (1.56, 1.34), (1.35, 1.45)], closed=True, fill=tint(RED, 0.7),
             color="ink", width=0.9)
    for x, y0, y1 in ((1.08, 1.17, 1.37), (1.18, 1.12, 1.42), (1.275, 1.1, 1.44), (1.37, 1.12, 1.42), (1.47, 1.17, 1.37)):
        a.path([(x, y0), (x, y1)], color=tint("ink", 0.4), width=0.4)
    for y, h in ((1.18, 0.24), (1.27, 0.28), (1.36, 0.22)):
        a.path([(1.275 - h, y), (1.275 + h, y)], color=tint("ink", 0.4), width=0.4)
    a.text((1.7, 1.36), "\\strut cloth bag", pos="right", gap=0)
    for k, (x, y) in enumerate(((1.15, 0.85), (1.42, 0.76), (1.25, 0.6))):
        cell(a, x, y, 0.06, seed=k)
    for k, x in enumerate((0.42, 0.62, 0.86, 1.05, 1.26, 1.5, 1.74, 1.93, 2.12)):
        (armed if k in (1, 4, 6) else cell)(a, x, FLOOR + 0.08, 0.06, seed=k)
    a.caption = "single cells"
    for j, x in enumerate((0.55, 1.03, 1.5, 1.97)):
        for k, (px, py) in enumerate(packed(x, FLOOR + 0.19, 0.18, 0.15, 0.115)):
            cell(b, px, py, 0.058, seed=k + j)
    b.caption = "clumps"
    for r in range(2):
        for k in range(16):
            x = X0 + 0.1 + 0.115 * k + 0.055 * r
            if x < X1 - 0.07:
                cell(d, x, FLOOR + 0.075 + 0.1 * r, 0.058, seed=3 * k + r)
    d.caption = "a crust"
    e.spline([(0.5, FLOOR + 0.035), (0.4, 0.4), (0.62, 0.64), (1.0, 0.7), (1.17, 0.88), (1.38, 0.88), (1.55, 0.7), (1.93, 0.64), (2.15, 0.4),
              (2.05, FLOOR + 0.035)], closed=True, fill=tint(RED, 0.6), color=tint(RED, 0.05), width=0.9)
    wet = tint("water", 0.8)
    tube(e, [(1.275, 0.92), (1.275, 0.6), (1.275, 0.42)], 0.14, wet)
    for m in (-1, 1):
        x = 1.275 + m * 0.5
        tube(e, [(x + m * 0.17, 0.62), (x + m * 0.09, 0.52)], 0.04, wet)
        tube(e, [(x, 0.44), (1.275, 0.44)], 0.08, wet)
        room(e, x, 0.44, 0.13, n=10, skip=((180, 50) if m > 0 else (0, 130)))
    e.path([(1.275, 0.72), (1.275, 1.3)], color="water", width=2.0, arrow="->")
    e.text((1.42, 1.3), "\\strut water out", pos="right", gap=0)
    e.caption = "a sponge"
