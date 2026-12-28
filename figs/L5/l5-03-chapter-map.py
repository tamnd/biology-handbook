"""L5, Chapter 3, fig:l5-03-chapter-map (index.md). Six sections in three groups: the pencil, the camera, and what holds for both."""

import numpy as np

from _l5_03 import CODE, GREY, LEAF, PALE, SHADE, bar, head, head_front, head_side, hibiscus, line, maple, oval, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.42
COLS = [(0.02, 1.58), (1.86, 3.43), (3.71, W - 0.02)]
BH = 0.92


def look(c, x, y):
    """An eye that looks at a leaf."""
    hibiscus(c, put(x + 0.30, y - 0.20, 0.42), 0.5)
    c.polygon(np.vstack([[(x - 0.56 + 0.5 * t, y + 0.13 * np.sin(np.pi * t)) for t in np.linspace(0, 1, 20)],
                         [(x - 0.06 - 0.5 * t, y - 0.13 * np.sin(np.pi * t)) for t in np.linspace(0, 1, 20)]]), fill="white", color="ink", width=1.1)
    c.circle((x - 0.31, y), 0.105, fill=GREY, color="ink", width=0.8)
    c.circle((x - 0.31, y), 0.045, fill="ink", color=None)


def steps(c, x, y):
    for i in range(5):
        a = x - 0.60 + 0.27 * i
        hibiscus(c, put(a + 0.06, y - 0.12, 0.31), 0.4, teeth=i > 1, veins=i > 1, stalk=i > 1, color="muted" if i < 2 else "ink", fill="white" if i < 4 else LEAF)


def scale(c, x, y):
    maple(c, put(x - 0.40, y + 0.06, 0.80), 0.7)
    bar(c, x - 0.40, y - 0.16, 0.32, color="accent")


def lost(c, x, y):
    """A frame, and sound waves that stay outside it."""
    c.polygon([(x - 0.46, y - 0.20), (x + 0.10, y - 0.20), (x + 0.10, y + 0.22), (x - 0.46, y + 0.22)], fill="white", color="ink", width=1.2)
    head_front(c, x - 0.18, y + 0.01, 0.17, 0.6)
    for r in (0.12, 0.21, 0.30):
        line(c, *[(x + 0.16 + r * np.cos(a), y + r * np.sin(a)) for a in np.linspace(-0.8, 0.8, 7)], color="accent", width=1.5)


def views(c, x, y):
    for i in range(3):
        a = x - 0.42 + 0.42 * i
        c.polygon([(a - 0.18, y - 0.20), (a + 0.18, y - 0.20), (a + 0.18, y + 0.20), (a - 0.18, y + 0.20)], fill="white", color="ink", width=1.0)
    head_front(c, x - 0.42, y, 0.155, 0.6)
    head_side(c, x, y + 0.05, 0.15, 0.6, stalk=0.8)
    hibiscus(c, put(x + 0.42, y - 0.13, 0.30), 0.4, fill=LEAF)


def good(c, x, y):
    c.rounded_rect(x - 0.36, y - 0.21, x + 0.36, y + 0.17, 0.05, color="ink", width=1.2, fill=PALE)
    c.polygon([(x - 0.15, y + 0.17), (x - 0.10, y + 0.24), (x + 0.10, y + 0.24), (x + 0.15, y + 0.17)], fill=PALE, color="ink", width=1.1)
    c.circle((x, y - 0.02), 0.155, fill="white", color="ink", width=1.2)
    c.circle((x, y - 0.02), 0.09, fill=SHADE, color="ink", width=0.8)


@figure("l5-03-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Pencil: 1 draw to look, 2 five steps. Camera: 4 views, 5 one good picture. Both: 3 how large, 6 what is lost. "
            "Arrows lead from the pencil and from the camera to the group for both.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Pencil", [("1  draw to look", look), ("2  five steps", steps)]),
              ("Both", [("3  how large", scale), ("6  what is lost", lost)]),
              ("Camera", [("4  views", views), ("5  one good picture", good)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.51 - 1.02 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.32, words)
    c.arrow((COLS[0][1] + 0.02, mid), (COLS[1][0] - 0.02, mid), color="ink", width=1.6)
    c.arrow((COLS[2][0] - 0.02, mid), (COLS[1][1] + 0.02, mid), color="ink", width=1.6)
