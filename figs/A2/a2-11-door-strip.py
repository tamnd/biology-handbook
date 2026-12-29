"""A2, Chapter 11, fig:a2-11-door-strip (Section 2). The four steps of the mechanism: in, shut, squeeze, hold."""

import numpy as np

from _a2_11 import CELL, FLUID, LYMPH, flaps, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.30
X, M = 0.61, 1.22       # the axis of the vessel, the width of a panel
TOP = 2.72


def tissue(c):
    c.polygon([(0, 0), (M, 0), (M, TOP), (0, TOP)], fill=FLUID, color=None)


def first(c, full):
    """The closed end of a first vessel. Its two flaps are open or shut."""
    tissue(c)
    for x, y, g in ((0.13, 0.30, 20), (1.06, 0.42, -30), (0.14, 2.35, 60), (1.10, 2.28, 15), (0.60, 0.16, 5)):
        c.polygon(oval(x, y, 0.105, 0.065, g, 24), fill=CELL, color="dna", width=0.7)
        c.polygon(oval(x, y, 0.04, 0.028, g, 14), fill="dna", color=None)
    d = 0.05 if full else 0.0
    up = [(0.29 - d, TOP), (0.29 - d, 2.10), (0.29 - d, 1.72), (0.29 - d if full else 0.20, 1.40)]
    low = [(0.285 if full else 0.45, 1.66), (0.275 if full else 0.35, 1.36), (0.29 - d, 1.00), (0.33 - d, 0.70), (0.45 - d, 0.50), (X, 0.43 - d)]
    left = sh.spline(low, 12)
    tube = np.vstack([[(0.29 - d, TOP), (0.29 - d, 1.60)], left[8:]])
    c.polygon(np.vstack([tube, ([2 * X, 0] + tube * [-1, 1])[::-1]]), fill=LYMPH, color=None)
    for m in (0, 1):
        f = (lambda q: [2 * X - q[0], q[1]]) if m else (lambda q: list(q))
        line(c, *[f(q) for q in up], width=1.8)
        tip = up[-1]
        for dy in (0.16, 0.02, -0.12):
            c.path([f(tip), f((0.03, tip[1] + dy))], color="membrane", width=0.8)
        if not m:
            line(c, *low, *[(2 * X - u, v) for u, v in low[-2::-1]], width=1.8)
        if not full:
            c.path([f(q) for q in sh.spline([(0.05, 1.05), (0.25, 1.24), (0.34, 1.52), (0.46, 1.86)], 10)], color="water", width=1.8, arrow="->")
        else:
            c.arrow(f((0.50, 1.46)), f((0.40, 1.46)), color="water", width=1.6)
            c.arrow(f((0.50, 1.20)), f((0.38, 1.20)), color="water", width=1.6)


def pump(c, half, open_, up, X=0.72):
    """An upright vessel with three valves. half is the half width of the middle piece, open_ the state of the valves from below."""
    ys = (0.60, 1.42, 2.24)
    p = [(0.27, 0.0), (0.27, 0.34), (0.20, 0.60), (half, 0.84), (half, 1.18), (0.20, 1.42), (0.27, 1.68), (0.27, 1.98), (0.20, 2.24), (0.27, 2.50), (0.27, TOP)]
    q = sh.spline(p, 12)
    lf, rt = q * [-1, 1] + [X, 0], q + [X, 0]
    c.polygon(np.vstack([lf, rt[::-1]]), fill=LYMPH, color=None)
    for s in (lf, rt):
        c.path(s, color=tint("energy", 0.45), width=3.6)
        c.path(s, color="ink", width=0.8)
    for y, o in zip(ys, open_):
        flaps(c, X, y - 0.05, 0.20, 90, o, 1.8)
    if up:
        c.arrow((X, 0.98), (X, 1.38), color="water", width=2.2)
        c.arrow((X, 1.66), (X, 1.96), color="water", width=2.2)
        for m in (-1, 1):
            c.arrow((X + m * 0.50, 1.01), (X + m * 0.24, 1.01), color="ink", width=2.2)
    else:
        c.arrow((X, 0.20), (X, 0.52), color="water", width=2.2)
        c.arrow((X, 0.80), (X, 1.12), color="water", width=2.2)


@figure("a2-11-door-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels. Panel a: the closed end of a lymph vessel in tissue; threads pull two flaps apart, and arrows show fluid going in. Panel b: the same vessel is full, and the flaps are pressed shut. "
            "Panel c: an upright vessel with three valves; the middle piece is squeezed from both sides, the valve below it is shut and the one above is open, and an arrow points up. Panel d: the middle piece "
            "is wide again; the valve above it is shut and the valve below it is open.")
def strip(a, b, d, e):
    for c, words in ((a, "in"), (b, "shut"), (d, "squeeze"), (e, "hold")):
        c.view(0, M, 0, TOP)
        c.caption = words
    first(a, False)
    first(b, True)
    pump(d, 0.13, (False, True, False), True)
    pump(e, 0.27, (True, False, False), False)
    say(a, X, 2.48, "vessel")
    say(a, X, 0.80, "threads")
    a.path([(0.46, 0.92), (0.09, 1.32)], color="ink", width=0.6)
    say(d, 0.02, 0.60, "shut", pos="right")
    say(d, 0.02, 1.42, "open", pos="right")
    say(e, 0.02, 0.60, "open", pos="right")
    say(e, 0.02, 1.42, "shut", pos="right")
