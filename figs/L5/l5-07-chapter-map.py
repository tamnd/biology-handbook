"""L5, Chapter 7, fig:l5-07-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_07 import DARK, PALE, RED, SOFT, WOOD, lines, oval, put, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def known(c, x, y):
    put(c, "sparrow", x - 0.1, y - 0.05, 0.36).shadow("accent")
    put(c, "wren", x + 0.17, y - 0.05, 0.257).shadow(DARK)
    c.segment((x - 0.27, y - 0.055), (x + 0.28, y - 0.055), color="ink", width=0.6)
    c.segment((x - 0.2, y - 0.17), (x + 0.16, y - 0.17), color="ink", width=1.4)


def marks(c, x, y):
    b = put(c, "robin", x + 0.02, y - 0.19, 0.56)
    b.body(tint(WOOD, 0.35), width=0.7)
    b.patch((0.42, 0.36), (0.33, 0.45), (0.25, 0.42), (0.21, 0.31), (0.15, 0.20), (0.15, 0.06), (0.26, 0.0), (0.40, 0.12), fill=RED)
    b.eye(0.03)


def words(c, x, y):
    c.rounded_rect(x - 0.25, y - 0.12, x + 0.25, y + 0.16, 0.06, color="ink", width=0.8, fill="white")
    c.polygon([(x - 0.12, y - 0.12), (x - 0.02, y - 0.12), (x - 0.14, y - 0.22)], fill="white", color="ink", width=0.8)
    c.segment((x - 0.115, y - 0.12), (x - 0.025, y - 0.12), color="white", width=1.4)
    c.text((x, y + 0.02), r"\strut coo", color="accent")


def picture(c, x, y):
    c.path([(x - 0.22, y + 0.2), (x - 0.22, y - 0.18), (x + 0.25, y - 0.18)], color="ink", width=0.8)
    for k in range(3):
        c.spline([(x - 0.16 + 0.14 * k, y + 0.12), (x - 0.13 + 0.14 * k, y + 0.05), (x - 0.11 + 0.14 * k, y + 0.03)], color="accent", width=1.5)
        c.spline([(x - 0.09 + 0.14 * k, y - 0.07), (x - 0.06 + 0.14 * k, y - 0.02), (x - 0.04 + 0.14 * k, y)], color="accent", width=1.5)


def app(c, x, y):
    c.rounded_rect(x - 0.13, y - 0.24, x + 0.13, y + 0.24, 0.04, color="ink", width=1.0, fill="white")
    c.text((x, y + 0.02), r"\strut\textbf{?}", color="accent")
    c.circle((x, y - 0.19), 0.018, color="ink", width=0.5, n=10)


def clock(c, x, y):
    c.circle((x, y), 0.22, color="ink", width=0.9, fill="white", n=40)
    t = np.radians(np.linspace(90, 30, 12))
    c.polygon([(x, y)] + [(x + 0.2 * np.cos(a), y + 0.2 * np.sin(a)) for a in t], fill="accent", color=None)
    for k in range(12):
        a = np.radians(30 * k)
        c.segment((x + 0.18 * np.cos(a), y + 0.18 * np.sin(a)), (x + 0.21 * np.cos(a), y + 0.21 * np.sin(a)), color="ink", width=0.6)


def scales(c, x, y):
    put(c, "dove", x - 0.02, y + 0.03, 0.44).shadow(DARK)
    u = np.linspace(-0.24, 0.24, 80)
    c.path(np.stack([x + u, y - 0.13 + 0.045 * np.sin(2 * np.pi * (4 * u + 14 * (u + 0.24) ** 2))], axis=1), color="accent", width=1.0)


def wrong(c, x, y):
    put(c, "tit", x, y - 0.12, 0.44).shadow(SOFT)
    c.segment((x - 0.2, y - 0.2), (x + 0.2, y + 0.2), color="accent", width=1.6)


STOPS = [
    (0.65, 2.55, known, ["A bird that", "you know"]),
    (1.95, 2.55, marks, ["Field", "marks"]),
    (3.25, 2.55, words, ["A song", "in words"]),
    (4.5, 2.55, picture, ["The sound", "picture"]),
    (0.75, 0.85, app, ["An app says", "a name"]),
    (2.0, 0.85, clock, ["Ten minutes", "at dawn"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-07-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows, each with a small drawing. Under the heading eye and ear: 1, a bird that"
            " you know; 2, field marks; 3, a song in words; 4, the sound picture. Under the heading how sure, and how many:"
            " 5, an app says a name; 6, ten minutes at dawn; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "eye and ear", color="mutedtext")
    c.text((2.65, 1.42), "how sure, and how many", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
