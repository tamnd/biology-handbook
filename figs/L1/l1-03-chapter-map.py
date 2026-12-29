"""L1, Chapter 3, fig:l1-03-chapter-map (index.md). The six stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l1_03 import CODE, LEAF, RIVER, SOIL, blade, flower, lines, mangrove, polar, rice, sun, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 3.5
R = 0.36


def salt_rice(c, x, y):
    rice(c, x - 0.08, y - 0.22, 0.46, width=1.1)
    for h in (0.0, 0.07, 0.14):
        t = np.linspace(0, 1, 30)
        c.path([(x + 0.05 + 0.21 * u, y - 0.23 + h + 0.018 * np.sin(4 * np.pi * u)) for u in t], color="water", width=1.1)


def tree(c, x, y):
    mangrove(c, x, y - 0.26, 0.56, width=1.2, leaves=False)


def cold(c, x, y):
    c.segment((x - 0.13, y - 0.14), (x - 0.13, y + 0.23), color="ink", width=5.2)
    c.segment((x - 0.13, y - 0.14), (x - 0.13, y + 0.23), color="white", width=3.6)
    c.circle((x - 0.13, y - 0.18), 0.075, fill="accent", color="ink", width=0.8)
    c.segment((x - 0.13, y - 0.18), (x - 0.13, y - 0.04), color="accent", width=1.8)
    for a in range(0, 180, 60):
        c.segment(polar(x + 0.13, y + 0.02, 0.15, a + 30), polar(x + 0.13, y + 0.02, 0.15, a + 210), color="water", width=1.1)
    for a in range(30, 390, 60):
        for d in (-22, 22):
            c.segment(polar(x + 0.13, y + 0.02, 0.09, a), polar(x + 0.13, y + 0.02, 0.135, a + d), color="water", width=0.8)


def light(c, x, y):
    sun(c, x + 0.10, y + 0.17, 0.06)
    c.polygon([(x - 0.27, y - 0.21), (x + 0.27, y - 0.21), (x + 0.33, y + 0.02), (x - 0.33, y + 0.02)], fill=RIVER, color=None)
    c.segment((x - 0.33, y + 0.02), (x + 0.33, y + 0.02), color="water", width=1.1)
    for a, b in ((112, 20), (90, 8), (68, -20)):
        blade(c, x - 0.08, y - 0.21, 0.16, a, b, 1.1)
    c.segment((x - 0.27, y - 0.21), (x + 0.27, y - 0.21), color="ink", width=0.8)


def bars(c, x, y):
    for k, h in enumerate((0.40, 0.17, 0.33)):
        x0 = x - 0.21 + 0.15 * k
        c.polygon([(x0, y - 0.2), (x0 + 0.11, y - 0.2), (x0 + 0.11, y - 0.2 + h), (x0, y - 0.2 + h)], fill="accent" if k == 1 else tint("ink", 0.75), color="ink", width=0.7)


def edge(c, x, y):
    c.polygon([(x - 0.29, y - 0.17), (x + 0.02, y + 0.21), (x + 0.29, y - 0.17)], fill=SOIL, color="ink", width=0.8)
    c.segment((x - 0.31, y + 0.03), (x + 0.31, y + 0.03), color="ink", width=0.9, dash="dashed")
    c.segment((x + 0.02, y + 0.08), (x + 0.02, y + 0.16), color=LEAF, width=1.1)
    flower(c, x + 0.02, y + 0.20, 0.07, width=0.4)


STOPS = [(0.90, 2.62, salt_rice, ["Rice", "and salt"]), (2.50, 2.62, tree, ["The", "mangrove"]), (4.10, 2.62, cold, ["The coldest", "night"]),
         (0.90, 0.90, light, ["Light"]), (2.50, 0.90, bars, ["The shortest", "supply"]), (4.10, 0.90, edge, ["Over the", "edge"])]


@figure("l1-03-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six stops in two rows. The top row, from left to right: a rice plant beside waves, titled rice and salt; a mangrove tree on arching roots, titled the mangrove; a "
            "thermometer beside a star of ice, titled the coldest night. The bottom row: a sun over water with a small plant at the bottom, titled light; three bars of which one is short, "
            "titled the shortest supply; a mountain with a flower beyond a dashed line, titled over the edge.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 4.88, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(4.97, low)], color="muted", width=1.1, arrow="->")
    c.text((2.50, 3.28), "conditions", color="mutedtext")
    c.text((1.70, 1.45), "resources", color="mutedtext")
    c.text((4.10, 1.45), "the test", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
