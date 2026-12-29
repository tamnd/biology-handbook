"""A2, Chapter 14, fig:a2-14-water-doors (section 5). One round of the loop for water in four steps.

After ref verney1947 (sensors), ref nielsen1995 (channels in bubbles move to the face towards the urine) and ref danziger2015. Not to scale."""

import numpy as np
from _a2_14 import BLOOD, CELL, FLUID, HORMONE, NUC, WALL, WATER, box, dots, oval, say, smooth, w

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
PW, PH = 2.60, 1.46
NERVE = tint("dna", 0.72)


def nerve(c, x, y, s, dash=False, fill=True):
    """The body of a nerve cell with short branches; the fibre leaves to the right."""
    arms = [sh.tube(smooth([(0.10 * np.cos(a), 0.10 * np.sin(a)), (0.30 * np.cos(a + 0.1), 0.28 * np.sin(a + 0.1)), (0.46 * np.cos(a - 0.1), 0.40 * np.sin(a - 0.1))]), np.linspace(0.13, 0.03, 29)) for a in np.radians([78, 135, 190, 245, 300])]
    out = sh.union([sh.blob(0.25, 0.22, 0, n=48), *arms], 0.012, 1.6, step=0.02)
    c.polygon(out * s + [x, y], fill=NERVE if fill else None, color="dna", width=0.9, **({"dash": "dashed"} if dash else {}))


def channel(c, x, y, a=0.0):
    """A door for water in a membrane that runs along the direction a: two short bars."""
    u = np.array([np.cos(a), np.sin(a)])
    o = np.array([-u[1], u[0]])
    for m in (-1, 1):
        p = np.array([x, y]) + m * 0.030 * u
        c.path([tuple(p - 0.05 * o), tuple(p + 0.05 * o)], color="#1B5E77", width=2.2)


def wall_cell(c, open_):
    """A cell of the drain: the urine at the left, the blood at the right."""
    x0, x1, y0, y1 = 0.62, 1.94, 0.10, 1.40
    box(c, 0.02, y0 - 0.06, x0, y1 + 0.02, FLUID, None)
    box(c, x1, y0 - 0.06, PW - 0.02, y1 + 0.02, "#EFC4BD", None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=CELL, color=WALL, width=1.6)
    c.polygon(oval(1.56, 0.36, 0.17, 0.13), fill=NUC, color="dna", width=0.8)
    spots = [(0.80, 1.14), (0.80, 0.74), (0.80, 0.34)] if open_ else [(1.00, 1.16), (1.22, 0.88), (0.98, 0.64), (1.14, 0.34)]
    r = 0.115
    for x, y in spots:
        if open_:
            t = np.linspace(np.radians(142), np.radians(-142), 40)
            q = [(x + r * 1.05 * np.cos(v), y + r * np.sin(v)) for v in t]
            c.path([(x0, q[0][1]), (x0, q[-1][1])], color=FLUID, width=3.4)
            c.polygon([(x0 - 0.02, q[0][1] + 0.02), *q, (x0 - 0.02, q[-1][1] - 0.02)], fill=FLUID, color=None)
            c.path([(x0, q[0][1] + 0.025), *q, (x0, q[-1][1] - 0.025)], color=WALL, width=1.6)
            for a in (55, 0, -55):
                v = np.radians(a)
                channel(c, x + r * np.cos(v), y + r * np.sin(v), v + np.pi / 2)
        else:
            c.circle((x, y), r, fill="white", color=WALL, width=1.4)
            for a in (90, 210, 330):
                v = np.radians(a)
                channel(c, x + r * np.cos(v), y + r * np.sin(v), v + np.pi / 2)
    say(c, 0.31, y1 - 0.10, "urine")
    say(c, 2.27, y1 - 0.10, "blood")


@figure("a2-14-water-doors", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels. Panel a: a nerve cell in the hypothalamus shrinks as water leaves it, and marks beside its fibre stand close together. Panel b: the end of the fibre in the pituitary gland lets small dots of hormone go into a blood vessel. "
            "Panel c: a cell in the wall of the drain, with hormone at the side of the blood and bubbles with channels that fuse with the side of the urine, and water arrows that cross the cell. Panel d: the same cell with the bubbles back inside and a tight face towards the urine.")
def loop(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, PW, 0, PH)
    # (a) the sensor
    c = a
    nerve(c, 0.78, 0.74, 1.30, dash=True, fill=False)
    c.spline([(0.95, 0.72), (1.4, 0.62), (2.0, 0.70), (2.56, 0.62)], color="dna", width=2.6)
    nerve(c, 0.78, 0.74, 0.92)
    c.polygon(oval(0.78, 0.74, 0.085), fill="white", color="dna", width=0.8)
    for v in (15, 105, 165, 218, 272):
        v = np.radians(v)
        p = np.array([0.78, 0.74])
        u = np.array([np.cos(v), np.sin(v)])
        c.arrow(tuple(p + 0.27 * u), tuple(p + 0.62 * u), color=WATER, width=2.0)
    for k in range(9):
        c.path([(1.62 + 0.09 * k, 0.88), (1.62 + 0.09 * k, 1.08)], color="ink", width=1.4)
    say(c, 1.98, 1.24, "fires faster")
    say(c, 0.40, 1.34, "water", color="ink")
    c.caption = "the sensor shrinks"
    # (b) the messenger
    c = b
    box(c, 0.02, 0.12, PW - 0.02, 0.62, "#EFC4BD", None)
    for y in (0.12, 0.62):
        c.path([(0.02, y), (PW - 0.02, y)], color=BLOOD, width=1.6)
    end = sh.union([sh.tube(np.linspace((0.10, 1.32), (0.86, 1.12), 20), 0.09), oval(1.02, 1.03, 0.30, 0.20, angle=-12)], 0.012, 1.4, step=0.02)
    c.polygon(end, fill=NERVE, color="dna", width=0.9)
    rs = np.random.default_rng(4)
    dots(c, [(0.88 + 0.075 * i + 0.03 * (j % 2), 1.11 - 0.07 * j) for i in range(5) for j in range(3)], HORMONE, 0.022)
    dots(c, [(1.0 + 0.10 * rs.normal(), y) for y in np.linspace(0.76, 0.66, 4)], HORMONE, 0.022)
    dots(c, [(x, rs.uniform(0.22, 0.54)) for x in np.linspace(0.85, 2.45, 16)], HORMONE, 0.022)
    c.arrow((1.75, 0.76), (2.30, 0.76), color=BLOOD, width=1.6)
    say(c, 1.44, 1.22, "vasopressin", pos="right", gap=0)
    c.path([(1.42, 1.20), (1.20, 1.08)], color="ink", width=0.6)
    say(c, 0.42, 0.37, "blood")
    c.caption = "the messenger goes out"
    # (c) the answer
    c = d
    wall_cell(c, True)
    for y in (0.95, 0.55):
        c.arrow((0.16, y), (2.44, y), color=WATER, width=2.0)
    for y in (1.22, 0.76, 0.26):
        c.path([(1.94, y - 0.07), (2.02, y - 0.05), (2.02, y + 0.05), (1.94, y + 0.07)], color="ink", width=1.2)
        c.circle((2.06, y), 0.035, fill=HORMONE, color=None)
    dots(c, [(2.30, 1.06), (2.42, 0.78), (2.24, 0.40), (2.46, 0.28), (2.34, 0.20)], HORMONE, 0.03)
    c.caption = "doors open, water follows"
    # (d) back
    c = e
    wall_cell(c, False)
    c.arrow((0.31, 1.10), (0.31, 0.16), color=WATER, width=2.0)
    for y in (1.12, 0.76, 0.26):
        c.path([(1.94, y - 0.07), (2.02, y - 0.05), (2.02, y + 0.05), (1.94, y + 0.07)], color="ink", width=1.2)
    c.caption = "doors taken in, a tight wall"
