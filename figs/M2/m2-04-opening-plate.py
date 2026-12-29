"""M2, Chapter 4, fig:m2-04-opening-plate. Red blood cells in single file, folded like parachutes, with glucose going in
and lactate coming out, and a window into one of them. 0.15 inches are one micrometre."""

import numpy as np
from _m2_04 import BACK, FILL, MAIN, MARK, inch, tint
from bhb.figlib import figure

UM = 0.15
HALF = 3.1 * UM                    # half the width of the vessel
CELLS = (-2.05, -0.10, 1.85)       # the noses of the cells look to the right


def cell(c, x, tilt=0.0):
    """A red cell folded like a parachute: a round nose at the right and a hollow at the back."""
    r = 2.65 * UM
    pts = [(1.0, 0.0), (0.86, 0.52), (0.35, 0.90), (-0.45, 1.0), (-1.05, 0.93), (-1.16, 0.72), (-0.88, 0.50), (-0.45, 0.30),
           (-0.28, 0.0), (-0.45, -0.30), (-0.88, -0.50), (-1.16, -0.72), (-1.05, -0.93), (-0.45, -1.0), (0.35, -0.90),
           (0.86, -0.52)]
    at = lambda p: (x + r * (p[0] + tilt * p[1]), r * p[1])
    c.spline([at(p) for p in pts], closed=True, color="energy", width=1.2, fill=tint("energy", 0.58), layer=FILL)
    c.spline([at(p) for p in ((0.70, 0.18), (0.55, 0.52), (0.18, 0.73))], color=tint("energy", 0.82), width=2.2, layer=MAIN)


def wall(c, side):
    """The wall of the vessel, with the flat nucleus of one of its cells."""
    x = np.linspace(-2.6, 2.6, 60)
    y = side * (HALF + 0.012 * np.sin(3.1 * x))
    out = side * (HALF + 0.085 + 0.045 * np.exp(-((x - side * 0.9) ** 2) / 0.05) + 0.012 * np.sin(3.1 * x))
    c.path([*zip(x, y), *zip(x[::-1], out[::-1])], closed=True, fill=tint("membrane", 0.72), color=tint("membrane", 0.72),
           width=0.1, layer=BACK)
    for line in (y, out):
        c.path(list(zip(x, line)), color="membrane", width=0.8, layer=FILL)
    n = side * 0.9
    c.spline([(n - 0.2, side * (HALF + 0.055)), (n, side * (HALF + 0.10)), (n + 0.2, side * (HALF + 0.055)),
              (n, side * (HALF + 0.03))], closed=True, color="dna", width=0.7, fill=tint("dna", 0.55), layer=MAIN)


def hexagon(c, p, r=0.10):
    c.path([(p[0] + r * np.cos(np.radians(60 * k)), p[1] + r * np.sin(np.radians(60 * k))) for k in range(6)], closed=True,
           color="ink", width=0.8, fill=tint("series1", 0.45), layer=MARK)


def three(c, p, turn, r=0.048):
    """A chain of three carbons."""
    u = np.array([np.cos(turn), np.sin(turn)])
    v = np.array([-u[1], u[0]])
    pts = [np.array(p) - 0.095 * u - 0.02 * v, np.array(p) + 0.03 * v, np.array(p) + 0.095 * u - 0.02 * v]
    c.path(pts, color="ink", width=1.0, layer=MARK)
    for q in pts:
        c.circle(q, r, fill=tint("series1", 0.45), color="ink", width=0.7, layer=MARK)


def window(c, x, y, r):
    """The round window: packed haemoglobin, each molecule four parts."""
    c.circle((x, y), r, fill=tint("energy", 0.80), color="ink", width=1.1, layer=FILL)
    rng = np.random.default_rng(4)
    d = 0.148
    for i in range(-6, 7):
        for j in range(-6, 7):
            p = np.array([d * (i + 0.5 * (j % 2)), d * 0.87 * j]) + rng.normal(0, 0.009, 2)
            if np.hypot(*p) > r - 0.085:
                continue
            a = rng.uniform(0, np.pi)
            for k in range(4):
                q = p + 0.032 * np.array([np.cos(a + k * np.pi / 2), np.sin(a + k * np.pi / 2)])
                c.circle(q + (x, y), 0.034, fill=tint("energy", 0.35 if k % 2 else 0.5), color="energy", width=0.35, layer=MAIN)


@figure("m2-04-opening-plate", size=(5.35, 2.95), alt="Three red blood cells folded like parachutes in a narrow vessel,"
        " glucose going into one of them and two three-carbon chains coming out, and a round window into the cell.")
def draw(c):
    inch(c)
    for side in (1, -1):
        wall(c, side)
    c.path([(-2.6, -HALF), (2.6, -HALF), (2.6, HALF), (-2.6, HALF)], closed=True, fill=tint("membrane", 0.93),
           color=tint("membrane", 0.93), width=0.1, layer=BACK)
    for x, tilt in zip(CELLS, (0.05, 0.0, -0.05), strict=True):
        cell(c, x, tilt)
    hexagon(c, (0.72, 0.17))
    c.arrow((0.60, 0.15), (0.17, 0.05), color="ink", width=1.2)
    for s in (1, -1):
        c.spline([(-0.27, s * 0.03), (-0.55, s * 0.05), (-0.82, s * 0.11)], color="ink", width=1.2, arrow="->", layer=MARK)
        three(c, (-1.02, s * 0.17), s * -0.35)
    x, y, r = -0.10, -1.50, 0.72
    window(c, x, y, r)
    c.circle((x + 0.02, -0.26), 0.055, color="ink", width=1.0, layer=MARK)
    for s in (1, -1):
        c.path([(x + 0.02 + s * 0.053, -0.275), (x + s * 0.60, y + 0.40)], color="ink", width=0.7, layer=MAIN)
    c.text((1.0, -0.98), "glucose", pos="right", size="small", gap=0)
    c.path([(0.77, 0.06), (1.02, -0.86)], color="muted", width=0.6, layer=MAIN)
    c.text((-1.35, -0.98), "lactate", pos="left", size="small", gap=0)
    c.path([(-1.05, -0.26), (-1.42, -0.86)], color="muted", width=0.6, layer=MAIN)
    c.text((0.78, -1.55), "haemoglobin", pos="right", size="small", gap=0)
    c.path([(0.42, -1.55), (0.75, -1.55)], color="ink", width=0.7, layer=MARK)
    c.path([(-2.45, -2.05), (-2.45 + 5 * UM, -2.05)], color="ink", width=1.6)
    c.text((-2.45 + 2.5 * UM, -2.02), "5 µm", pos="above", gap=0)
