"""L5, Chapter 14, fig:l5-14-chapter-map (index.md). The study from the question to the page, eight stops, each with a small
drawing."""

import numpy as np

from _l5_14 import BLUE, CODE, GREEN, WOOD, coin, ellipse, fence, hedge, lines, pairs, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def wonder(c, x, y):
    c.polygon(ellipse(0.2, 0.14, x, y + 0.06), fill=tint(BLUE, 0.85), color="ink", width=0.8)
    c.circle((x - 0.1, y - 0.13), 0.035, color="ink", width=0.7, fill=tint(BLUE, 0.85), n=14)
    c.circle((x - 0.17, y - 0.2), 0.02, color="ink", width=0.7, fill=tint(BLUE, 0.85), n=12)
    c.text((x, y + 0.06), "\\textbf{?}", color="accent")


def place(c, x, y):
    hedge(c, x - 0.29, x - 0.03, y - 0.13, 0.22, leaves=False)
    fence(c, x + 0.05, x + 0.28, y - 0.13, 0.2, posts=3, mesh=0.07)


def plan(c, x, y):
    c.polygon([(x - 0.15, y - 0.21), (x + 0.15, y - 0.21), (x + 0.15, y + 0.21), (x - 0.15, y + 0.21)], fill="white", color="ink", width=0.8)
    for k in range(5):
        q = y + 0.14 - 0.07 * k
        c.circle((x - 0.1, q), 0.014, color=None, fill="accent", n=10)
        c.segment((x - 0.06, q), (x + 0.11, q), color="ink", width=0.7)


def dots(c, x, y):
    pairs(c, x, y, 0.17, 0.055)


def swap(c, x, y):
    coin(c, x, y, 0.17)


def page(c, x, y):
    c.polygon([(x - 0.16, y - 0.22), (x + 0.16, y - 0.22), (x + 0.16, y + 0.22), (x - 0.16, y + 0.22)], fill="white", color="ink", width=0.8)
    c.segment((x - 0.11, y + 0.16), (x + 0.11, y + 0.16), color="ink", width=1.4)
    for k in range(4):
        c.segment((x - 0.11, y - 0.04 - 0.045 * k), (x + 0.11, y - 0.04 - 0.045 * k), color="muted", width=0.6)
    for a, b in ((0.1, 0.04), (0.08, 0.05), (0.03, 0.09)):
        c.segment((x - 0.07, y + 0.01 + a), (x + 0.07, y + 0.01 + b), color="accent", width=0.8)


def scales(c, x, y):
    c.polygon(ellipse(0.23, 0.12, x, y), fill=tint(GREEN, 0.45), color="ink", width=0.8)
    c.polygon([(x + 0.23 * np.cos(t), y + 0.12 * np.sin(t)) for t in np.linspace(0, np.pi, 20)], fill="white", color="ink", width=0.8)
    c.segment((x - 0.31, y), (x + 0.23, y), color="ink", width=1.0)


def wrong(c, x, y):
    c.segment((x - 0.13, y - 0.13), (x + 0.13, y + 0.13), color="accent", width=2.0)
    c.segment((x - 0.13, y + 0.13), (x + 0.13, y - 0.13), color="accent", width=2.0)


STOPS = [
    (0.65, 2.55, wonder, ["I wonder"]),
    (1.95, 2.55, place, ["What else", "differs?"]),
    (3.25, 2.55, plan, ["A plan"]),
    (0.55, 0.85, dots, ["Dots", "first"]),
    (1.56, 0.85, swap, ["Swap", "the labels"]),
    (2.57, 0.85, page, ["One page"]),
    (3.58, 0.85, scales, ["Across", "scales"]),
    (4.59, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-14-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops, each with a small drawing. Before the count: 1, I wonder; 2, what else differs; 3, a"
            " plan. After the count: 4, dots first; 5, swap the labels; 6, one page. Then 7, across scales, and 8, wrong"
            " ideas. Between the two rows stands the word count.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.12
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.22, low)], color="muted", width=1.1, arrow="->")
    c.text((1.95, 3.2), "before the count", color="mutedtext")
    c.text((1.56, 1.42), "after the count", color="mutedtext")
    c.rounded_rect(4.0, 2.27, 4.95, 2.83, 0.08, color="accent", width=1.4, fill="white")
    lines(c, 4.475, 2.63, ["the count:", "32 visits"], color="accent")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
