"""M1, Chapter 14, fig:m1-14-chapter-map. The seven stops of the chapter."""

import math

import numpy as np
from _m1_14 import ENZ, INH, SUB, body, chapter_map, inch, plug, wedge
from bhb.figlib import figure, tint


def alike(p, col):
    body(p, 0, -0.03, 0.46)
    plug(p, 0, -0.03, 0.46, color=INH, k=0.45)


def beans(p, col):
    for i, f in enumerate(("white", "series5", "ink", "ink", "white", "series5", "ink")):
        row, k = divmod(i, 3) if i < 6 else (2, 1)
        x, y = 0.13 * (k - 1), 0.11 * (row - 1)
        t = np.linspace(0, 2 * math.pi, 20, endpoint=False)
        p.polygon(np.stack([x + 0.055 * np.cos(t), y + 0.035 * np.sin(t)], 1), fill=f, color="ink", width=0.6)


def mould(p, col):
    p.spline([(0, -0.22), (0.01, -0.10), (0.0, 0.02)], color="plastid", width=1.4)
    for a in (-32, 0, 32):
        d = np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
        p.path([(0, 0.01), 0.09 * d + (0, 0.01)], color="plastid", width=1.3)
        for k in range(3):
            q = (0.125 + 0.045 * k) * d + (0, 0.01)
            p.circle(q, 0.021, fill=tint("plastid", 0.4), color="plastid", width=0.5)


def side(p, col):
    body(p, -0.02, -0.03, 0.42, extra=True)
    wedge(p, -0.02, -0.03, 0.42)


def mark(p, col):
    p.circle((-0.07, 0), 0.12, fill=tint(ENZ, 0.75), color=ENZ, width=0.9)
    p.path([(0.05, 0), (0.11, 0)], color=INH, width=1.8)
    p.circle((0.15, 0), 0.05, fill=INH, color=INH, width=0.8)


def wall(p, col):
    for row in range(3):
        y = -0.15 + 0.10 * row
        for k in range(-1, 2 if row % 2 else 1):
            x0 = 0.16 * k + (0.0 if row % 2 == 0 else -0.08)
            p.path([(x0, y), (x0 + 0.15, y), (x0 + 0.15, y + 0.09), (x0, y + 0.09)], closed=True, color="wall",
                   fill=tint("wall", 0.6), width=0.7)


def hill(p, col):
    t = np.linspace(-0.23, 0.23, 40)
    p.path([(u, -0.15 + 0.26 * math.exp(-((u / 0.09) ** 2)) - 0.10 * (u + 0.23)) for u in t], color=SUB, width=1.4)
    p.circle((0, 0.15), 0.035, fill=INH, color=INH, width=0.6)


@figure("m1-14-chapter-map", size=(5.29, 1.35),
        alt="A row of seven round pictures joined by arrows. A look-alike: an enzyme with an orange molecule in its active site."
            " A bag of beans: white, red and black beans. A mould: a stalk with chains of spores. Other places: an orange"
            " molecule in the side of an enzyme. A mark: an orange ball joined to an enzyme. A wall: rows of bricks. The top"
            " of the hill: a curve with an orange ball on its top.")
def draw(c):
    inch(c)
    chapter_map(c, [("a look-|alike", alike), ("a bag|of beans", beans), ("a mould", mould), ("other|places", side),
                    ("a mark", mark), ("a wall", wall), ("the top of|the hill", hill)], width=5.25)
