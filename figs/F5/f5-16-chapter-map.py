"""F5, Chapter 16, fig:f5-16-chapter-map (index.md). The nine stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _f5_16 import CODE, lines, sunflower, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def half(c, x, y):
    for k in range(9):
        p, q, r = x - 0.15 + 0.15 * (k % 3), y + 0.15 - 0.15 * (k // 3), 0.045
        if k < 5:
            c.circle((p, q), r, color="ink", width=0.7, fill="ink", n=14)
        else:
            c.segment((p - r, q - r), (p + r, q + r), color="accent", width=1.1)
            c.segment((p - r, q + r), (p + r, q - r), color="accent", width=1.1)


def plant(c, x, y):
    sunflower(c, x, y - 0.26, 0.4, head=0.1, most=0.15, width=0.5)


def check(c, x, y):
    c.path([(x - 0.23, y + 0.18), (x - 0.23, y - 0.18), (x + 0.25, y - 0.18)], color="ink", width=0.8)
    s = np.linspace(-1, 1, 13)
    c.path([(x + 0.2 * k, y - 0.01 + 0.14 * np.tanh(2.6 * k)) for k in s], color="ink", width=1.2)
    c.circle((x, y - 0.01), 0.07, color="accent", width=1.3, n=24)


def screen(c, x, y, s=1.0):
    c.rounded_rect(x - 0.12 * s, y - 0.06 * s, x + 0.12 * s, y + 0.11 * s, 0.02, color="ink", width=0.8, fill="white")
    c.path([(x - 0.07 * s, y - 0.06 * s), (x - 0.09 * s, y - 0.12 * s), (x + 0.09 * s, y - 0.12 * s), (x + 0.07 * s, y - 0.06 * s)], color="ink", width=0.8)


def two_machines(c, x, y):
    for m, words in ((-1, "1{.}2"), (1, "1{.}4")):
        screen(c, x + 0.155 * m, y - 0.05, 1.05)
        c.text((x + 0.155 * m, y + 0.165), words)


def page(c, x, y):
    c.polygon([(x - 0.17, y - 0.23), (x + 0.17, y - 0.23), (x + 0.17, y + 0.12), (x + 0.07, y + 0.23), (x - 0.17, y + 0.23)], fill="white", color="ink",
              width=0.8)
    c.path([(x + 0.07, y + 0.23), (x + 0.07, y + 0.12), (x + 0.17, y + 0.12)], color="ink", width=0.7)


def file(c, x, y):
    page(c, x, y)
    for k, m in enumerate((0.05, 0.0, 0.05)):
        q = y + 0.05 - 0.1 * k
        c.path([(x - 0.07 + m, q + 0.035), (x - 0.11 + m, q), (x - 0.07 + m, q - 0.035)], color="ink", width=0.8)
        c.path([(x + 0.05 + m * 0.4, q + 0.035), (x + 0.09 + m * 0.4, q), (x + 0.05 + m * 0.4, q - 0.035)], color="ink", width=0.8)


def licence(c, x, y):
    page(c, x, y)
    for k in range(3):
        c.segment((x - 0.11, y + 0.1 - 0.06 * k), (x + (0.02 if k == 0 else 0.11), y + 0.1 - 0.06 * k), color="muted", width=0.8)
    c.circle((x + 0.05, y - 0.12), 0.065, color="accent", width=1.0, fill=tint("accent", 0.8), n=20)
    c.path([(x + 0.015, y - 0.12), (x + 0.04, y - 0.15), (x + 0.09, y - 0.09)], color="accent", width=1.0)


def own(c, x, y):
    c.rounded_rect(x - 0.02, y - 0.09, x + 0.2, y + 0.09, 0.04, color="ink", width=0.9, fill="white")
    c.arrow((x - 0.27, y), (x - 0.03, y), width=1.0)
    c.spline([(x + 0.09, y + 0.09), (x + 0.0, y + 0.22), (x - 0.14, y + 0.04)], color="ink", width=0.7, dash="dashed", arrow="->")


def scales(c, x, y):
    for a, s in ((-0.17, 0.5), (0.12, 1.0)):
        for m in (-1, 1):
            c.rounded_rect(x + a - 0.075 * s, y + m * 0.11 * s - 0.05 * s, x + a + 0.075 * s, y + m * 0.11 * s + 0.05 * s, 0.02 * s, color="ink",
                           width=0.8, fill="white")
        c.segment((x + a, y - 0.055 * s), (x + a, y + 0.055 * s), color="ink", width=0.8, arrow="->")


def wrong(c, x, y):
    c.rounded_rect(x - 0.21, y - 0.08, x + 0.21, y + 0.19, 0.06, color="ink", width=0.8, fill="white")
    c.path([(x - 0.08, y - 0.08), (x - 0.13, y - 0.21), (x + 0.03, y - 0.08)], color="ink", width=0.8)
    c.segment((x - 0.08, y - 0.02), (x + 0.08, y + 0.13), color="accent", width=1.4)
    c.segment((x - 0.08, y + 0.13), (x + 0.08, y - 0.02), color="accent", width=1.4)


STOPS = [
    (0.65, 2.55, half, ["Half would", "not run"]),
    (1.95, 2.55, plant, ["A sunflower", "of 1919"]),
    (3.25, 2.55, check, ["Check", "values"]),
    (4.5, 2.55, two_machines, ["Another", "machine"]),
    (0.55, 0.85, file, ["A file for", "machines"]),
    (1.6, 0.85, licence, ["A", "licence"]),
    (2.6, 0.85, own, ["Your own", "model"]),
    (3.6, 0.85, scales, ["Across", "scales"]),
    (4.6, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("f5-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with nine stops in two rows, each with a small drawing. Under the heading what goes wrong: 1, half"
            " would not run; 2, a sunflower of 1919; 3, check values; 4, another machine. Under the heading what to hand"
            " over: 5, a file for machines; 6, a licence; 7, your own model; 8, across scales; 9, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.08
    c.path([(0.08, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "what goes wrong", color="mutedtext")
    c.text((2.65, 1.42), "what to hand over", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
