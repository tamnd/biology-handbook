"""E4, Chapter 2, fig:e4-02-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_02 import CLAY, CLAY2, DARKSEA, GREY, LAST, SEA, SKIN, box, flat_leaf, larva, layers, pes, say, seal, turtle, w
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.37


def beach(c, x, y):
    c.segment((x - 0.29, y - 0.12), (x + 0.29, y - 0.12), color="muted", width=1.6)
    seal(c, x - 0.27, y - 0.045, 0.52, width=0.6)


def rot(c, x, y):
    larva(c, x - 0.29, y + 0.12, 0.58, width=0.45, muscle=False)
    larva(c, x - 0.29, y - 0.12, 0.58, width=0.45, head=False, fins=False, belly=False, muscle=False)


def clay(c, x, y):
    layers(c, x - 0.24, x + 0.24, [y - 0.1, y, y + 0.1, y + 0.18], [CLAY, CLAY2, CLAY, CLAY2], y - 0.2, wave=0.006, width=0.3)
    flat_leaf(c, x - 0.17, y - 0.005, 0.34, width=0.5, thick=0.045)


def lake(c, x, y):
    box(c, x - 0.24, y - 0.04, x + 0.24, y + 0.2, SEA)
    box(c, x - 0.24, y - 0.18, x + 0.24, y - 0.04, DARKSEA)
    box(c, x - 0.24, y - 0.24, x + 0.24, y - 0.18, CLAY2)
    turtle(c, x - 0.15, y + 0.07, 0.3, width=0.5)


def pieces(c, x, y):
    for k, (x0, n) in enumerate(((-0.26, 6), (-0.03, 3), (0.13, 2))):
        for i in range(n):
            u = x + x0 + 0.045 * i
            a = 0.10 * np.sin(1.3 * i + k)
            c.path([(u, y - 0.03 - a), (u, y + 0.03 + a)], color="muted", width=0.8)
            c.circle((u, y + 0.03 + a), 0.022, fill=LAST, color="ink", width=0.4, n=16)
            c.circle((u, y - 0.03 - a), 0.022, fill=SKIN, color="ink", width=0.4, n=16)


def page(c, x, y):
    box(c, x - 0.2, y - 0.25, x + 0.2, y + 0.25, "white", "ink", 0.8)
    for k in range(6):
        v = y + 0.18 - 0.072 * k
        c.path([(x - 0.15, v), (x + 0.15, v)], color=GREY, width=1.0)
    for a, b, r in ((0.02, 0.12, 0.07), (-0.09, -0.06, 0.055), (0.1, -0.13, 0.05)):
        c.circle((x + a, y + b), r, fill="white", color="ink", width=0.6, dash="dashed", n=30)


STOPS = [
    (0.72, 2.62, beach, ["A dead", "seal"]),
    (1.95, 2.62, rot, ["What rots", "first"]),
    (3.2, 2.62, clay, ["A leaf", "in clay"]),
    (4.42, 2.62, lake, ["Beds with", "soft parts"]),
    (1.05, 0.9, lambda c, x, y: pes(c, x - 0.05, y - 0.27, 0.54, width=0.5, claws=False), ["The hand", "in the sand"]),
    (2.65, 0.9, pieces, ["Molecules", "that last"]),
    (4.25, 0.9, page, ["Holes in", "the record"]),
]


@figure("e4-02-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a dead seal on a beach, a whole and a rotted larva of a lamprey, a leaf between layers of clay, a turtle in a lake with a dark lower"
            " part, a footprint with five toes, a string of DNA in pieces, and a page with holes.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for x, y, t in ((1.33, 3.28, "decay"), (3.82, 3.28, "burial"), (2.65, 1.5, "other traces, and what is missing")):
        say(c, x, y, t, color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
