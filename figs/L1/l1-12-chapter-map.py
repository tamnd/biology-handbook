"""L1, Chapter 12, fig:l1-12-chapter-map. The path of the chapter in seven stops. Our own drawing, not to scale."""

import numpy as np

from _l1_12 import CODE, ICE, LAVA, SOIL, STONE, broadleaf, boulder, flame, rect, say, seedling, snag, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 3.1


def burned(c, x, y):
    snag(c, x - 0.24, y, 0.62, key="m1")
    snag(c, x + 0.24, y, 0.56, key="m2")
    flame(c, x, y, 0.42)


def furrows(c, x, y):
    for k in range(3):
        a = x - 0.30 + 0.30 * k
        c.spline([(a - 0.15, y), (a - 0.08, y + 0.12), (a + 0.08, y + 0.12), (a + 0.15, y)], fill=SOIL, color="ink", width=0.8, closed=True)
    seedling(c, x, y + 0.11, 0.36, width=1.3)


def island(c, x, y):
    c.polygon([(x - 0.42, y + 0.10), (x - 0.13, y + 0.48), (x - 0.06, y + 0.43), (x + 0.05, y + 0.42), (x + 0.12, y + 0.49), (x + 0.42, y + 0.10)], fill=LAVA, color="ink", width=1.0)
    for dy, half in ((0.08, 0.50), (0.0, 0.38)):
        xs = np.linspace(x - half, x + half, 40)
        c.path(np.stack([xs, y + dy + 0.018 * np.sin((xs - x) * 34)], axis=1), color="water", width=1.4)


def ice_tongue(c, x, y):
    c.polygon([(x - 0.17, y + 0.55), (x + 0.17, y + 0.55), (x + 0.13, y + 0.32), (x + 0.22, y + 0.08), (x + 0.10, y), (x - 0.10, y), (x - 0.22, y + 0.08), (x - 0.13, y + 0.32)], fill=ICE, color="ink", width=0.9)
    for q in (-0.05, 0.06):
        c.segment((x + q, y + 0.48), (x + 1.5 * q, y + 0.10), color="water", width=0.8)
    for m in (-1, 1):
        c.polygon([(x + 0.50 * m, y), (x + 0.24 * m, y), (x + 0.15 * m, y + 0.32), (x + 0.24 * m, y + 0.56), (x + 0.36 * m, y + 0.40)], fill=STONE, color="ink", width=0.9)


def turning(c, x, y):
    boulder(c, x, y, 0.27, 0.36, key="map")
    c.spline([(x - 0.36, y + 0.30), (x - 0.20, y + 0.52), (x + 0.06, y + 0.56), (x + 0.28, y + 0.46), (x + 0.38, y + 0.26)], color="ink", width=1.2, arrow="->")


def table(c, x, y):
    for r in range(3):
        for k in range(3):
            a, b = x - 0.30 + 0.20 * k, y + 0.02 + 0.17 * (2 - r)
            rect(c, a, b, a + 0.20, b + 0.17, fill=tint("plastid", 0.45 if r == k else 0.88), color="ink", width=0.8)


def question(c, x, y):
    broadleaf(c, x - 0.10, y, 0.58, half=0.19, key="map")
    say(c, x + 0.25, y + 0.34, "?", size="large")


TOP = [(0.62, burned, ["The forest", "that burned"]), (1.88, furrows, ["A field left", "to itself"]),
       (3.14, island, ["Lava with", "no seeds"]), (4.40, ice_tongue, ["Ground that", "the ice left"])]
LOW = [(1.05, turning, ["The boulders", "that turn over"]), (2.51, table, ["A forest as a", "table of chances"]),
       (3.97, question, ["Does it", "come back?"])]


@figure("l1-12-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. Top row: a flame between two black trunks, the forest that burned; three furrows with a seedling, a field left to itself; an island with a"
            " crater, lava with no seeds; a tongue of ice between two hills, ground that the ice left. Bottom row: a boulder under a curved arrow, the boulders that turn over; a table of"
            " three rows and columns, a forest as a table of chances; a tree with a question mark, does it come back.")
def chapter_map(c):
    c.view(0, W, 0, H)
    for y, stops in ((2.22, TOP), (0.56, LOW)):
        c.path([(0.02, y), (W - 0.02, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.14)
            for k, one in enumerate(title):
                say(c, x, y - 0.17 - 0.175 * k, one)
