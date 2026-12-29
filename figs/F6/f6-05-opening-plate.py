"""F6, Chapter 5, fig:f6-05-opening-plate (index.md). Squares of string between the aspens, and the table of 1922."""

import numpy as np

from _f6_05 import BROWN, GRASS, WOOD, head, plant, plots, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

W, H = w(1), 3.50
FAR = 2.05                         # the height of the edge between the ground and the sky
AT = (2.05, 2.75)                  # the point to which the sides of the squares run


def ground(u, v):
    """A place on the ground: u along the front edge in inches, v from 0 (front) to 1 (back edge of the squares)."""
    k = 0.36 * v
    return u + (AT[0] - u) * k, 0.42 + (AT[1] - 0.42) * k


def aspen(c, x, y, tall, seed, k=1.0):
    """A thin aspen: a pale trunk with dark marks, and a loose crown of round leaves."""
    rs = sh.rng("aspen", seed)
    lean = rs.uniform(-0.05, 0.05)
    line = sh.spline([(x, y), (x + lean, y + 0.5 * tall), (x + 0.5 * lean, y + tall)], 10)
    for t, m in ((0.52, -1), (0.60, 1), (0.70, -1), (0.78, 1)):
        a = np.array([x + lean * 0.9, y + t * tall])
        c.path([a, a + (m * 0.13 * tall, 0.12 * tall)], color=tint("ink", 0.45), width=0.8 * k)
    c.polygon(sh.tube(line, np.linspace(0.055, 0.02, len(line)) * k), fill="white", color=tint("ink", 0.35), width=0.7 * k)
    for t in rs.uniform(0.04, 0.55, 7):
        c.segment((x + lean * 2 * t - 0.016 * k, y + t * tall), (x + lean * 2 * t + 0.012 * k, y + t * tall), color="ink", width=1.0 * k)
    for shade, r in ((tint("plastid", 0.70), 0.050), (tint("plastid", 0.45), 0.038)):
        pts = []
        while len(pts) < int(70 * tall):
            u, v = rs.uniform(-1, 1, 2)
            if u * u + v * v < 1:
                pts.append((x + 0.5 * lean + 0.23 * tall * u, y + 0.79 * tall + 0.25 * tall * v))
        c.stipple(pts, r * k, color=shade, layer=MAIN)


@figure("f6-05-opening-plate", size=(W, H), aspect="equal",
        alt="Open grassy land with a few thin aspens behind it. Four squares of string lie side by side on the "
            "ground, with low plants of several shapes in them. A sheet on a board has the columns area and species, "
            "with the rows 1, 4.375, then 2, 5.817, then 4, 7.600 and 240, 27.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, FAR), (W, FAR), (W, H), (0, H)], fill=tint("water", 0.92), color=None)
    far = np.stack([np.linspace(0, W, 60), FAR + 0.10 + 0.05 * np.sin(np.linspace(0, 9, 60)) + 0.03 * np.sin(np.linspace(1, 23, 60))], 1)
    c.polygon(np.vstack([far, [(W, FAR - 0.02), (0, FAR - 0.02)]]), fill=tint("plastid", 0.75), color=None)
    c.polygon([(0, 0), (W, 0), (W, FAR), (0, FAR)], fill=tint("wall", 0.80), color=None)
    for x, y, t, s, k in ((1.02, 2.00, 1.00, 4, 0.8), (4.18, 2.02, 0.95, 7, 0.8), (4.72, 2.00, 1.12, 8, 0.85), (1.62, 2.02, 0.92, 2, 0.75), (2.62, 2.00, 1.08, 3, 0.8), (3.42, 2.02, 0.90, 5, 0.75), (0.44, 1.88, 1.42, 1, 1.05), (2.12, 1.90, 1.34, 6, 1.0)):
        aspen(c, x, y, t, s, k)
    rs = sh.rng("tufts", 2)
    for x, y in zip(rs.uniform(0.1, 3.75, 34), np.sort(rs.uniform(0.12, 1.90, 34))[::-1]):
        u0, u1 = 0.05 + 0.0 * y, 3.75
        if 0.38 < y < 1.32 and u0 < x < u1:
            continue
        plant(c, "grass", x, y, 0.10 + 0.05 * (2 - y), k=0.55)
    side = 0.93
    for i in range(4):
        q = [ground(0.10 + i * side, 0), ground(0.10 + (i + 1) * side, 0), ground(0.10 + (i + 1) * side, 1), ground(0.10 + i * side, 1)]
        c.polygon(q, fill=tint("wall", 0.90), color="ink", width=1.4)
    grow = [  # square, place across, place back, plant, size
        (0, 0.36, 0.58, "fern", 0.36), (0, 0.76, 0.62, "round", 0.28), (0, 0.45, 0.18, "grass", 0.30), (0, 0.80, 0.15, "narrow", 0.36),
        (1, 0.30, 0.55, "flower", 0.34), (1, 0.72, 0.52, "fern", 0.36), (1, 0.25, 0.14, "round", 0.30), (1, 0.68, 0.14, "grass", 0.32),
        (2, 0.36, 0.64, "narrow", 0.32), (2, 0.70, 0.62, "grass", 0.28), (2, 0.24, 0.14, "fern", 0.44), (2, 0.70, 0.13, "flower", 0.40),
        (3, 0.28, 0.64, "round", 0.28), (3, 0.66, 0.52, "fern", 0.34), (3, 0.30, 0.13, "grass", 0.30), (3, 0.72, 0.12, "round", 0.30)]
    for i, u, v, kind, s in sorted(grow, key=lambda g: -g[2]):
        plant(c, kind, *ground(0.10 + (i + u) * side, v), s * (1 - 0.30 * v), k=0.9)
    for i in range(5):
        for v in (1, 0):
            x, y = ground(0.10 + i * side, v)
            c.polygon([(x - 0.022, y - 0.05), (x + 0.022, y - 0.05), (x + 0.022, y + 0.11 - 0.03 * v), (x - 0.022, y + 0.11 - 0.03 * v)], fill=BROWN, color="ink", width=0.6)
    # the board with the sheet
    x0, y0, x1, y1 = 3.97, 0.30, 5.20, 2.02
    c.rounded_rect(x0, y0, x1, y1, 0.06, fill=WOOD, color="ink", width=1.2)
    c.polygon([(x0 + 0.08, y0 + 0.09), (x1 - 0.08, y0 + 0.09), (x1 - 0.08, y1 - 0.12), (x0 + 0.08, y1 - 0.12)], fill="white", color="ink", width=0.8)
    m = (x0 + x1) / 2
    c.rounded_rect(m - 0.17, y1 - 0.15, m + 0.17, y1 + 0.03, 0.03, fill=tint("ink", 0.55), color="ink", width=0.9)
    head(c, x0 + 0.375, y1 - 0.31, "area")
    head(c, x0 + 0.90, y1 - 0.31, "species")
    c.segment((x0 + 0.13, y1 - 0.43), (x1 - 0.13, y1 - 0.43), width=0.8)
    table = dict(plots())
    for i, (area, words) in enumerate(((1, "4.375"), (2, "5.817"), (4, "7.600"), (240, "27"))):
        assert abs(table[area] - float(words)) < 1e-9
        y = y1 - 0.61 - i * 0.235 - (0.10 if area == 240 else 0)
        say(c, x0 + 0.375, y, str(area))
        say(c, x0 + 0.90, y, words)
    c.stipple([(m, y1 - 0.61 - 2.5 * 0.235 - d) for d in (0.0, 0.05, 0.10)], 0.018, color="muted", layer=MAIN)
