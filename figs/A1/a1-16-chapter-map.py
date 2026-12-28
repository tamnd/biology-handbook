"""A1, Chapter 16, fig:a1-16-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _a1_16 import BLUE, CODE, GREEN, Pen, bag, bead, beetle, lines, moth, mussel, tag, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def nameless(c, x, y):
    moth(c, x - 0.04, y + 0.08, 0.42)
    tag(c, x + 0.1, y - 0.17, 0.2, 0.14, "", to=(x - 0.08, y + 0.02))


def names(c, x, y):
    mussel(c, x, y + 0.08, 0.42)
    for k in (-1, 0, 1):
        tag(c, x + 0.17 * k, y - 0.17 - 0.03 * (k == 0), 0.13, 0.09, "")
        c.segment((x + 0.17 * k, y - 0.13 - 0.03 * (k == 0)), (x + 0.05 * k, y - 0.03), color="ink", width=0.5)


def dots(c, x, y):
    for i in range(6):
        for j in range(6):
            red = i == 5 and j == 0
            c.circle((x - 0.2 + 0.08 * i, y - 0.2 + 0.08 * j), 0.028, color=None, fill="accent" if red else tint("ink", 0.35), n=10)


def crown(c, x, y):
    tree(c, x, y - 0.27, 0.6)
    for a, b, q in ((-0.12, 0.1, 30), (0.1, 0.12, 120), (0.0, 0.19, 80)):
        beetle(c, x + a, y + b, 0.11, angle=q, colour="ink", light=0.0, width=0.4)


def once(c, x, y):
    bag(c, x - 0.05, y - 0.24, 0.5)
    for k, (a, b) in enumerate(((0.2, -0.2), (0.24, -0.06), (0.19, 0.08))):
        bead(c, x + a, y + b, 0.055, k + 1)


def province(c, x, y):
    c.spline([(x - 0.23, y - 0.03), (x - 0.12, y + 0.18), (x + 0.02, y + 0.12), (x + 0.15, y + 0.2), (x + 0.24, y + 0.02), (x + 0.1, y - 0.09),
              (x + 0.03, y - 0.22), (x - 0.12, y - 0.18)], closed=True, fill=tint(GREEN, 0.75), color="ink", width=0.7)
    rng = np.random.default_rng(3)
    for a, b in rng.normal(0, 0.045, (16, 2)):
        c.circle((x + 0.09 + a, y + 0.05 + b), 0.013, color=None, fill="ink", n=8)
    c.circle((x - 0.1, y - 0.08), 0.013, color=None, fill="ink", n=8)


def scales(c, x, y):
    c.polygon([(x - 0.08, y - 0.18), (x + 0.25, y - 0.18), (x + 0.25, y + 0.15), (x - 0.08, y + 0.15)], fill=tint(GREEN, 0.7), color="ink", width=0.7)
    c.polygon([(x - 0.27, y - 0.18), (x - 0.15, y - 0.18), (x - 0.15, y - 0.06), (x - 0.27, y - 0.06)], fill=tint(GREEN, 0.3), color="ink", width=0.7)


def stranger(c, x, y):
    c.rounded_rect(x - 0.16, y - 0.23, x + 0.16, y + 0.23, 0.04, color="ink", width=0.8, fill=tint(BLUE, 0.85))
    c.text((x, y), "\\textbf{?}", color="accent")


STOPS = [
    (0.65, 2.55, nameless, ["A moth", "without a name"]),
    (1.95, 2.55, names, ["Many names,", "one mussel"]),
    (3.25, 2.55, dots, ["Counting", "names"]),
    (4.5, 2.55, crown, ["From trees", "to millions"]),
    (0.75, 0.85, once, ["Seen", "only once"]),
    (2.0, 0.85, province, ["One", "province"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, stranger, ["Ten", "strangers"]),
]


@figure("a1-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows, each with a small drawing. Under the heading what has a name, and"
            " what does not: 1, a moth without a name; 2, many names, one mussel; 3, counting names; 4, from trees to"
            " millions. Under the heading what we have missed: 5, seen only once; 6, one province; 7, across scales; 8,"
            " ten strangers.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "what has a name, and what does not", color="mutedtext")
    c.text((2.65, 1.42), "what we have missed", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
