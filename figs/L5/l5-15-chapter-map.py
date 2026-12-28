"""L5, Chapter 15, fig:l5-15-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _l5_15 import CODE, GREY, LEAF, OLD, PALE, SHADE, box, head, leafy, orange_tip, say, w, writing  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.42
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]
BH = 0.92


def parts(c, x, y):
    c.polygon(box(x - 0.42, y - 0.23, x + 0.42, y + 0.23), fill="white", color="ink", width=1.0)
    for k in range(4):
        yy = y + 0.155 - 0.103 * k
        c.circle((x - 0.33, yy), 0.032, fill="accent", color=None)
        c.segment((x - 0.25, yy), (x + 0.02, yy), color="muted", width=1.3)
    orange_tip(c, x + 0.225, y, 0.33, 0.2, 0.6)


def path(c, x, y):
    leafy(c, x - 0.58, x - 0.30, y - 0.21, y + 0.10, seed=4, r=0.06, k=0.7)
    c.arrow((x - 0.25, y), (x - 0.10, y), color="ink", width=1.3)
    for k in range(3):
        c.polygon(box(x - 0.04 + 0.035 * k, y - 0.15 + 0.045 * k, x + 0.13 + 0.035 * k, y + 0.07 + 0.045 * k), fill="white", color="ink", width=0.8)
    c.arrow((x + 0.23, y), (x + 0.37, y), color="ink", width=1.3)
    c.path([(x + 0.42, y + 0.19), (x + 0.42, y - 0.19), (x + 0.68, y - 0.19)], color="ink", width=1.2)
    for a, b in ((0.05, 0.05), (0.10, 0.14), (0.15, 0.17), (0.21, 0.29)):
        c.circle((x + 0.42 + a, y - 0.19 + b), 0.022, fill="accent", color=None)


def label(c, x, y):
    c.path([(x - 0.55, y + 0.13), (x - 0.42, y - 0.08), (x - 0.30, y + 0.02)], color="ink", width=1.0)
    c.polygon([(x - 0.28, y - 0.18), (x + 0.50, y - 0.18), (x + 0.50, y + 0.18), (x - 0.28, y + 0.18), (x - 0.36, y + 0.09), (x - 0.36, y - 0.09)], fill=OLD, color="ink", width=1.0)
    c.circle((x - 0.29, y), 0.028, fill="white", color="ink", width=0.7)
    writing(c, x - 0.20, x + 0.42, y + 0.09, 3, step=0.09, color="membrane", width=1.3)


def errors(c, x, y):
    """A pin in the middle of a country, and the last page of a calendar."""
    land = np.array([(-0.62, 0.05), (-0.52, 0.20), (-0.34, 0.17), (-0.18, 0.21), (-0.07, 0.04), (-0.15, -0.15), (-0.32, -0.21), (-0.50, -0.14)])
    c.spline(land + [x, y], closed=True, fill=PALE, color="ink", width=0.9)
    for m in (1, -1):
        c.segment((x - 0.41, y - 0.06 * m), (x - 0.29, y + 0.06 * m), color="accent", width=2.0)
    c.polygon(box(x + 0.10, y - 0.21, x + 0.54, y + 0.20), fill="white", color="ink", width=1.0)
    c.polygon(box(x + 0.10, y + 0.11, x + 0.54, y + 0.20), fill=GREY, color="ink", width=1.0)
    say(c, x + 0.32, y - 0.055, r"\textbf{31}", color="accent")


def hidden(c, x, y):
    c.polygon(box(x - 0.24, y - 0.24, x + 0.24, y + 0.24), fill="white", color="ink", width=1.0)
    for k in (-0.08, 0.08):
        c.segment((x + k, y - 0.24), (x + k, y + 0.24), color="muted", width=0.7)
        c.segment((x - 0.24, y + k), (x + 0.24, y + k), color="muted", width=0.7)
    t = np.linspace(0, 2 * np.pi, 40)
    c.polygon(np.stack([x + 0.17 * np.cos(t), y + 0.17 * np.sin(t)], axis=1), fill=SHADE, color="accent", width=1.4)
    say(c, x, y, r"\textbf{?}", color="accent")


def copies(c, x, y):
    """A notebook, a file and a house."""
    c.polygon(box(x - 0.60, y - 0.18, x - 0.30, y + 0.20), fill=LEAF, color="ink", width=1.0)
    c.segment((x - 0.55, y - 0.18), (x - 0.55, y + 0.20), color="ink", width=0.8)
    c.polygon([(x - 0.14, y - 0.19), (x + 0.14, y - 0.19), (x + 0.14, y + 0.12), (x + 0.06, y + 0.20), (x - 0.14, y + 0.20)], fill="white", color="ink", width=1.0)
    writing(c, x - 0.09, x + 0.09, y + 0.06, 3, step=0.08, last=0.7)
    c.polygon([(x + 0.32, y - 0.19), (x + 0.60, y - 0.19), (x + 0.60, y + 0.04), (x + 0.32, y + 0.04)], fill=PALE, color="ink", width=1.0)
    c.polygon([(x + 0.27, y + 0.04), (x + 0.65, y + 0.04), (x + 0.46, y + 0.21)], fill=SHADE, color="ink", width=1.0)


@figure("l5-15-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Make: 1 four parts, 2 from hedge to study. Read: 3 an old label, 4 errors that travel. Take care: 5 a place to "
            "hide, 6 who may use it. Arrows join the groups.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Make", [("1  four parts", parts), ("2  from hedge to study", path)]),
              ("Read", [("3  an old label", label), ("4  errors that travel", errors)]),
              ("Take care", [("5  a place to hide", hidden), ("6  who may use it", copies)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.51 - 1.02 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.32, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)
