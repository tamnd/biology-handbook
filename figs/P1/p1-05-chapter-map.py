"""P1, Chapter 5, fig:p1-05-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _p1_05 import GREEN, GREY, PALE, XYLEM, band, head, line, oval, ray, rice_strand, say, taproot, tuft, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def much(c, x, y):
    tuft(c, x - 0.34, y + 0.27, 0.54, 0.60, n=11, width=0.9)
    taproot(c, x + 0.36, y + 0.27, 0.54, 0.46, n=7, width=3.0)


def tip(c, x, y):
    c.polygon(sh.spline([(x - 0.13, y + 0.28), (x - 0.13, y - 0.02), (x, y - 0.18), (x + 0.13, y - 0.02), (x + 0.13, y + 0.28)], 8), fill="white", color="ink", width=0.9)
    t = np.linspace(-1.5, 1.5, 24)
    c.polygon(np.vstack([np.stack([x + 0.15 * np.sin(t), y - 0.06 - 0.17 * np.cos(t)], axis=1), np.stack([x - 0.13 * np.sin(t), y - 0.03 - 0.10 * np.cos(t)], axis=1)]), fill=GREY, color="ink", width=0.9)
    c.polygon([(x - 0.03, y + 0.28), (x - 0.03, y + 0.06), (x + 0.03, y + 0.06), (x + 0.03, y + 0.28)], fill=XYLEM, color="ink", width=0.5)


def hairs(c, x, y):
    for s in (-1, 1):
        for k in range(9):
            q = x - 0.52 + 0.13 * k
            line(c, (q, y), (q + 0.01, y + s * 0.15), (q, y + s * 0.25), color="ink", width=0.8)
    c.polygon([(x - 0.62, y - 0.07), (x + 0.62, y - 0.07), (x + 0.62, y + 0.07), (x - 0.62, y + 0.07)], fill="white", color="ink", width=0.9)


def across(c, x, y):
    c.polygon(oval(x, y, 0.27), fill=PALE, color="ink", width=0.9)
    for k in range(12):
        c.polygon(band(x, y, 0.11, 0.165, 30 * k, 30 * k + 30, n=4), fill="white", color="ink", width=0.5)
        c.path([ray((x, y), 30 * k, 0.11), ray((x, y), 30 * k, 0.165)], color="ink", width=1.8)
    c.polygon(oval(x, y, 0.105), fill="white", color=None)
    c.circle((x, y), 0.06, fill=XYLEM, color="ink", width=0.5)
    c.arrow((x + 0.62, y), (x + 0.08, y), color="water", width=1.1)


def air(c, x, y):
    c.polygon(oval(x, y, 0.27), fill=PALE, color="ink", width=0.9)
    for k in range(8):
        c.polygon(band(x, y, 0.12, 0.22, 45 * k + 6, 45 * k + 39, n=6), fill="white", color="ink", width=0.6)
    rice_strand(c, x, y, 0.09, 0.4)


def pull(c, x, y):
    tuft(c, x, y + 0.04, 0.30, 0.70, n=9, width=0.9)
    for u in (-1, -0.4, 0.4, 1):
        line(c, (x + 0.03 * u, y + 0.03), (x + 0.10 * u, y + 0.15), (x + 0.24 * u, y + 0.25), color=GREEN, width=1.8)
    c.arrow((x + 0.50, y - 0.18), (x + 0.50, y + 0.26), color="ink", width=2.0)


def lab(c, x, y):
    c.rounded_rect(x - 0.58, y - 0.24, x + 0.58, y + 0.24, 0.05, fill=GREY, color="ink", width=0.9)
    for q in (-0.36, 0.0, 0.36):
        c.polygon(oval(x + q, y + 0.12, 0.06, 0.045), fill=PALE, color="ink", width=0.6)
        for k in range(4):
            line(c, (x + q - 0.065, y + 0.03 - 0.04 * k), (x + q + 0.065, y + 0.03 - 0.04 * k), color="white", width=0.7)
        line(c, (x + q, y + 0.08), (x + q + 0.01, y - 0.05), (x + q, y - 0.19), color="white", width=2.0)


@figure("p1-05-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The search: 1 how much root, 2 the tip, 3 root hairs. What comes in: 4 across the root, 5 air under water. The hold: 6 pull "
            "and push, 7 grow a fur. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The search", [("1  how much root", much), ("2  the tip", tip), ("3  root hairs", hairs)]),
              ("What comes in", [("4  across the root", across), ("5  air under water", air)]),
              ("The hold", [("6  pull and push", pull), ("7  grow a fur", lab)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.11)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
