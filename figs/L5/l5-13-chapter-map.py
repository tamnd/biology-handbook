"""L5, Chapter 13, fig:l5-13-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_13 import BLUE, BROWN, CODE, RED, bead, fish, jar, lines, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def beads(c, x, y):
    jar(c, x, y - 0.24, 0.36, 0.46, width=0.8)
    for k in range(12):
        bead(c, x - 0.12 + 0.08 * (k % 4), y - 0.185 + 0.075 * (k // 4), 0.034, red=k in (1, 6, 8))


def plus(c, x, y):
    for k in range(3):
        bead(c, x - 0.17 + 0.13 * k, y - 0.08, 0.055, red=k == 0)
    c.circle((x + 0.22, y - 0.08), 0.055, color="accent", width=1.0, fill="white")
    say(c, x + 0.02, y + 0.12, "$+1$", color="accent")


def span(c, x, y):
    c.segment((x - 0.2, y), (x + 0.26, y), color="ink", width=1.2)
    for a in (-0.2, 0.26):
        c.segment((x + a, y - 0.07), (x + a, y + 0.07), color="ink", width=1.2)
    c.circle((x - 0.06, y), 0.045, color=None, fill="accent")


def leak(c, x, y):
    jar(c, x - 0.03, y - 0.16, 0.34, 0.4, width=0.8)
    for k in range(6):
        bead(c, x - 0.13 + 0.08 * (k % 3), y - 0.105 + 0.075 * (k // 3), 0.034, red=k == 4)
    c.segment((x + 0.14, y - 0.12), (x + 0.14, y - 0.02), color="white", width=2.2)
    bead(c, x + 0.2, y - 0.08, 0.034, red=True)
    bead(c, x + 0.24, y - 0.2, 0.034, red=True)


def drained(c, x, y):
    c.polygon([(x - 0.16, y - 0.17), (x + 0.16, y - 0.17), (x + 0.2, y - 0.09), (x - 0.2, y - 0.09)], fill=tint(BLUE, 0.4), color=None)
    c.path([(x - 0.3, y + 0.12), (x - 0.24, y + 0.0), (x - 0.16, y - 0.17), (x + 0.16, y - 0.17), (x + 0.24, y + 0.0), (x + 0.3, y + 0.12)], color="ink", width=1.1)
    fish(c, x - 0.05, y - 0.06, 0.2)
    fish(c, x + 0.09, y - 0.13, 0.15, mirror=True)
    c.segment((x - 0.22, y + 0.06), (x + 0.22, y + 0.06), color="muted", width=0.9, dash="dashed")


def camera(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.14, x + 0.22, y + 0.12, 0.03, color="ink", width=1.0, fill=tint("ink", 0.7))
    c.polygon([(x - 0.08, y + 0.12), (x - 0.05, y + 0.18), (x + 0.05, y + 0.18), (x + 0.08, y + 0.12)], fill=tint("ink", 0.7), color="ink", width=1.0)
    c.circle((x, y - 0.01), 0.095, color="ink", width=1.0, fill="white")
    c.circle((x, y - 0.01), 0.05, color="ink", width=0.7, fill=tint(BLUE, 0.3))


def scales(c, x, y):
    c.polygon([(x - 0.08, y - 0.18), (x + 0.25, y - 0.18), (x + 0.25, y + 0.15), (x - 0.08, y + 0.15)], fill=tint(BLUE, 0.7), color="ink", width=0.7)
    c.polygon([(x - 0.27, y - 0.18), (x - 0.15, y - 0.18), (x - 0.15, y - 0.06), (x - 0.27, y - 0.06)], fill=tint(BLUE, 0.3), color="ink", width=0.7)
    for a, b in ((0.0, -0.1), (0.12, 0.05), (0.18, -0.09), (0.02, 0.07)):
        c.circle((x + a, y + b), 0.022, color=None, fill="ink", n=10)
    c.circle((x - 0.21, y - 0.12), 0.012, color=None, fill="ink", n=8)


def wrong(c, x, y):
    c.rounded_rect(x - 0.24, y - 0.12, x + 0.24, y + 0.18, 0.05, color="ink", width=0.9, fill=tint("ink", 0.88))
    c.polygon([(x - 0.1, y - 0.12), (x - 0.14, y - 0.24), (x + 0.02, y - 0.12)], fill=tint("ink", 0.88), color="ink", width=0.9)
    c.segment((x - 0.095, y - 0.12), (x + 0.015, y - 0.12), color=tint("ink", 0.88), width=1.6)
    for m in (1, -1):
        c.segment((x - 0.08, y + 0.03 - 0.08 * m), (x + 0.08, y + 0.03 + 0.08 * m), color="accent", width=1.8)


STOPS = [
    (0.65, 2.55, beads, ["Beads", "in a jar"]),
    (1.95, 2.55, plus, ["One added", "to each"]),
    (3.25, 2.55, span, ["An honest", "range"]),
    (4.5, 2.55, leak, ["When the", "jar leaks"]),
    (0.75, 0.85, drained, ["A drained", "pond"]),
    (2.0, 0.85, camera, ["Without", "catching"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-13-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops, each with a small drawing. First row, in the jar: 1, beads in a jar; 2, one added to each; 3, an honest range; 4, when the jar leaks."
            " Second row, out of the jar: 5, a drained pond; 6, without catching; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    say(c, 2.65, 3.25, "in the jar", color="mutedtext")
    say(c, 2.65, 1.42, "out of the jar", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
