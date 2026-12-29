"""Helpers shared by the figures of F6, Chapter 12, "A small world". One unit of a drawing is one inch on the page.

A living square is dark and an empty one is white. A value in memory is a box with its name above it, and a slice is a row of
boxes with a small box that points to the row. A snail has a coiled shell. The scales of the lizard are cells of a lattice of
hexagons, and their colours come from a rule with chance, not from an animal.
"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LIVE = tint("ink", 0.18)
PALE = tint("ink", 0.93)
LINE = tint("ink", 0.62)
NEW = tint("accent", 0.80)
LEAF = tint("plastid", 0.35)
ALGA = tint("plastid", 0.66)
BARE = "white"
BLACK = tint("ink", 0.12)
SHELL = tint("membrane", 0.45)
FOOT = tint("ink", 0.62)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color, **kw)


def code(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color, **kw)


def square(c, x, y, s, fill="white", color=LINE, width=0.7, **kw):
    """A square with its lower left corner at (x, y)."""
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color=color, width=width, **kw)


def world(c, x, y, rows, s, dots=(), frame=True):
    """A grid of the Game of Life from rows of text; (x, y) is its lower left corner. dots are squares with a small mark."""
    n = len(rows)
    for r, text in enumerate(rows):
        for k, ch in enumerate(text):
            square(c, x + k * s, y + (n - 1 - r) * s, s, fill=LIVE if ch == "#" else "white")
    for r, k in dots:
        c.circle((x + (k + 0.5) * s, y + (n - 0.5 - r) * s), 0.13 * s, n=16, fill="accent", color=None)
    if frame:
        c.polygon([(x, y), (x + len(rows[0]) * s, y), (x + len(rows[0]) * s, y + n * s), (x, y + n * s)], color="ink", width=1.0)


def small(c, x, y, wide=0.30, high=0.24, name="", to=None, fill=None):
    """The small box of a slice, which points to a row; (x, y) is its lower left corner."""
    c.rounded_rect(x, y, x + wide, y + high, 0.05, fill=fill or tint("water", 0.85), color="ink", width=0.9)
    if name:
        code(c, x + wide / 2, y + high + 0.12, name)
    if to is not None:
        c.arrow((x + 0.6 * wide, y + high / 2), to, width=1.0)


def snail(c, x, y, s, angle=0.0, k=1.0):
    """A snail seen from the side of its shell: s is its length, and it creeps in the direction of the angle."""
    def q(pts):
        return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror=False)
    c.polygon(q(sh.spline([(-0.52, -0.13), (-0.2, -0.20), (0.25, -0.18), (0.52, -0.08), (0.46, 0.06), (0.2, 0.02), (-0.2, -0.02)], 8, closed=True)), fill=FOOT, color="ink", width=0.7 * k)
    for a, b in (((0.42, 0.02), (0.56, 0.17)), ((0.34, 0.02), (0.42, 0.20))):
        c.path(q([a, b]), color="ink", width=0.9 * k)
    c.polygon(q(sh.blob(0.30, 0.27, 0.0, n=30) + (-0.07, 0.10)), fill=SHELL, color="ink", width=0.8 * k)
    t = np.linspace(0, 3.4 * math.pi, 50)
    r = 0.21 * (1 - t / (3.9 * math.pi))
    c.path(q(np.stack([-0.07 + r * np.cos(t), 0.10 + r * np.sin(t)], axis=1)), color="ink", width=0.7 * k)


# ------------------------------------------------------------------------------------------------ a skin of six-sided scales
def hexagon(x, y, r):
    t = np.radians(np.arange(6) * 60 + 30)
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


def lattice(n_rows, n_cols, step):
    """The middles of the scales: odd rows stand half a step to the right."""
    return {(i, j): (step * (j + 0.5 * (i % 2)), step * math.sqrt(3) / 2 * i) for i in range(n_rows) for j in range(n_cols)}


def around(i, j):
    a = i % 2
    return [(i, j - 1), (i, j + 1), (i + 1, j - 1 + a), (i + 1, j + a), (i - 1, j - 1 + a), (i - 1, j + a)]


def skin(n_rows, n_cols, rounds, seed=1):
    """The colours after some rounds: a scale changes with the chance 0.25 when more than half of its neighbours have its own
    colour, and with the chance 0.01 when not. The first colours come from the toss of a coin. True is green."""
    rs = sh.rng("skin", seed)
    now = {(i, j): bool(rs.rand() < 0.5) for i in range(n_rows) for j in range(n_cols)}
    for _ in range(rounds):
        after = {}
        for (i, j), own in now.items():
            near = [now[p] for p in around(i, j) if p in now]
            crowded = sum(v == own for v in near) > len(near) / 2
            after[i, j] = own != bool(rs.rand() < (0.25 if crowded else 0.01))
        now = after
    return now


# ----------------------------------------------------------------------------------------------------- the Game of Life
GLIDER = [".#....", "..#...", "###...", "......", "......", "......"]
BLINKER = [".....", ".....", ".###.", ".....", "....."]


def near(rows, r, c):
    """How many living squares touch the square in row r and column c."""
    return sum(rows[i][j] == "#" for i in range(max(r - 1, 0), min(r + 2, len(rows))) for j in range(max(c - 1, 0), min(c + 2, len(rows[0]))) if (i, j) != (r, c))


def fate(alive, n):
    return n == 3 or (alive and n == 2)


def step(rows):
    return ["".join("#" if fate(ch == "#", near(rows, r, c)) else "." for c, ch in enumerate(text)) for r, text in enumerate(rows)]


def sweep(rows, upto):
    """The planted fault: the squares change in the grid that is still being read. The sweep stops after `upto` rows."""
    g = [list(t) for t in rows]
    for r in range(upto):
        for c in range(len(g[0])):
            g[r][c] = "#" if fate(g[r][c] == "#", near(g, r, c)) else "."
    return ["".join(t) for t in g]


# ------------------------------------------------------------------------------- numbers of the program examples/F6/c12plot
# The glass after 24 hours (g is green), the squares of the 20 snails as (row, column), and the way of snail 0.
GLASS = [
    "gggggggg..g..ggggggg", ".gg.gg..gg..gggggggg", "..g.....gggggggggggg", "gg.ggggggggg...gg..g", "ggggggggggggg..g..gg", "gggg.gggggggg.......",
    "ggggggggggggggggg...", "gggg......ggg..g..gg", "ggggggg.g.g.gg...ggg", "ggggggggg.ggggg...gg", "gg.g...gggggg.g...gg", "g...ggg.ggg.g.g..ggg",
    "....gggggggg.g.ggggg", "g.g.g.gggggggggggggg", "ggg..ggggggggggggggg", "gg.g...ggggggggggggg", "........gggggggggggg", "...g..ggggggggg.g.gg",
    ".g...ggggggggg..gg.g", "g...ggggggggggg..g.g",
]
SNAILS = [
    (16, 4), (18, 15), (5, 17), (18, 3), (12, 2), (4, 16), (10, 13), (6, 18), (2, 6), (7, 7), (3, 12), (17, 4), (7, 14), (15, 6), (12, 1), (17, 1),
    (0, 12), (9, 15), (2, 0), (16, 1),
]
TRACK = [
    (19, 2), (19, 3), (19, 2), (18, 2), (18, 1), (18, 0), (18, 0), (18, 1), (18, 2), (18, 3), (18, 2), (18, 3), (18, 2), (17, 2), (18, 2), (17, 2),
    (16, 2), (15, 2), (16, 2), (16, 3), (15, 3), (15, 4), (16, 4), (16, 5), (16, 4),
]
# The green share of the glass at hours 0, 2, 4 and so on to 200, for snails that walk and for snails that jump.
WALK = [
    1.0000, 0.9100, 0.8550, 0.8200, 0.7800, 0.7550, 0.7400, 0.7250, 0.7300, 0.7225, 0.7025, 0.7050, 0.7075, 0.6875, 0.6975, 0.6950, 0.6775, 0.6625,
    0.6750, 0.6750, 0.6875, 0.7000, 0.6925, 0.6850, 0.6700, 0.6600, 0.6700, 0.6675, 0.6625, 0.6675, 0.6425, 0.6500, 0.6400, 0.6250, 0.6375, 0.6275,
    0.6375, 0.6375, 0.6250, 0.6125, 0.5975, 0.5975, 0.5900, 0.6000, 0.5925, 0.6075, 0.6050, 0.6075, 0.6225, 0.6100, 0.5925, 0.6075, 0.6100, 0.6225,
    0.6100, 0.6425, 0.6425, 0.6200, 0.6300, 0.6375, 0.6275, 0.6275, 0.6350, 0.6225, 0.6350, 0.6450, 0.6325, 0.6275, 0.6425, 0.6400, 0.6025, 0.6100,
    0.5925, 0.6100, 0.6200, 0.6250, 0.6200, 0.6425, 0.6475, 0.6200, 0.6275, 0.6375, 0.6475, 0.6325, 0.6450, 0.6700, 0.6700, 0.6675, 0.6650, 0.6475,
    0.6400, 0.6525, 0.6525, 0.6675, 0.6425, 0.6375, 0.6300, 0.6200, 0.6225, 0.6525, 0.6700,
]
JUMP = [
    1.0000, 0.9075, 0.8350, 0.7650, 0.7125, 0.6725, 0.6450, 0.5950, 0.5775, 0.5675, 0.5525, 0.5325, 0.5150, 0.5225, 0.5275, 0.5125, 0.5125, 0.5150,
    0.5375, 0.5425, 0.5375, 0.5275, 0.5250, 0.5150, 0.5300, 0.5325, 0.5175, 0.4975, 0.4850, 0.4825, 0.4925, 0.5100, 0.5100, 0.4975, 0.5200, 0.5025,
    0.5150, 0.5275, 0.5100, 0.5100, 0.5050, 0.5150, 0.5075, 0.5100, 0.5050, 0.5100, 0.5200, 0.5300, 0.5375, 0.5400, 0.5175, 0.5125, 0.5500, 0.5500,
    0.5550, 0.5450, 0.5275, 0.5175, 0.5050, 0.5125, 0.5350, 0.5300, 0.5175, 0.5100, 0.4825, 0.4875, 0.5075, 0.4950, 0.4825, 0.4775, 0.4925, 0.5250,
    0.5150, 0.5375, 0.5500, 0.5450, 0.5800, 0.5575, 0.5600, 0.5600, 0.5725, 0.5725, 0.5650, 0.5950, 0.6000, 0.5650, 0.5725, 0.5600, 0.5500, 0.5250,
    0.4850, 0.5100, 0.5025, 0.4925, 0.4950, 0.5050, 0.5100, 0.5175, 0.5175, 0.5375, 0.5200,
]
# Seed 1 of the program gene: the letters of each generation from 1 on, and the parent of each copy.
GENE = [
    ("bbddegjkklll", [1, 1, 3, 3, 4, 6, 9, 10, 10, 11, 11, 11]),
    ("bbbbddeegkll", [0, 1, 1, 1, 3, 3, 4, 4, 5, 7, 9, 10]),
    ("bbbbbdeegkkl", [0, 1, 1, 1, 2, 4, 6, 7, 8, 9, 9, 11]),
    ("bbbbbbdeeell", [2, 2, 2, 3, 4, 4, 5, 6, 6, 7, 11, 11]),
    ("bbbbbdeeelll", [1, 1, 2, 2, 5, 6, 7, 7, 9, 10, 10, 10]),
    ("bbbbeeeeelll", [0, 3, 4, 4, 6, 6, 6, 7, 7, 9, 9, 11]),
    ("bbbbbeeeelll", [0, 1, 1, 3, 3, 5, 6, 7, 8, 9, 10, 11]),
    ("bbbbbbbeeeel", [1, 2, 2, 2, 3, 4, 4, 5, 7, 7, 8, 10]),
    ("bbbbbbbbbell", [0, 1, 1, 2, 3, 3, 4, 5, 6, 10, 11, 11]),
    ("bbbbbbbellll", [0, 1, 4, 4, 5, 7, 7, 9, 10, 11, 11, 11]),
    ("bbbbbbbbblll", [0, 0, 1, 1, 1, 6, 6, 6, 6, 9, 11, 11]),
    ("bbbbbbbbbbll", [0, 0, 0, 1, 2, 2, 3, 3, 7, 8, 9, 10]),
    ("bbbbbbbbbbbl", [2, 2, 3, 3, 4, 5, 6, 6, 7, 7, 9, 10]),
    ("bbbbbbbbbbbl", [2, 2, 3, 5, 5, 5, 6, 6, 7, 8, 9, 11]),
    ("bbbbbbbbbbbl", [1, 2, 2, 3, 4, 4, 4, 4, 6, 9, 9, 11]),
    ("bbbbbbbbbbbb", [0, 0, 2, 3, 4, 4, 4, 5, 5, 6, 6, 10]),
]
