"""B1, Chapter 14, fig:b1-14-summary (summary.md). The cause, the meeting and the road."""

import numpy as np

from _b1_14 import FAINT, GREY, RED, bar, basin, head, person, say, w
from bhb.figlib import figure

W, H = w(1), 2.30
EDGES = [(0.02, 1.66), (1.74, 3.56), (3.64, W - 0.02)]


def cause(c, x):
    c.path([(x - 0.68, 0.50), (x + 0.70, 0.50)], color="ink", width=0.8)
    c.path([(x + 0.18, 0.50), (x + 0.18, 1.78)], color="muted", width=1.1, dash="dashed")
    c.path([(x - 0.66, 0.98), (x - 0.46, 0.90), (x - 0.30, 1.42), (x - 0.12, 1.30), (x + 0.02, 1.44), (x + 0.18, 1.26), (x + 0.32, 0.64), (x + 0.68, 0.68)], color="accent", width=1.8)
    c.path([(x - 0.66, 0.90), (x - 0.46, 0.98), (x - 0.30, 0.84), (x - 0.12, 0.78), (x + 0.02, 0.82), (x + 0.18, 0.74), (x + 0.32, 0.60), (x + 0.68, 0.62)], color="ink", width=1.8)
    basin(c, x + 0.50, 1.22, 0.42, 0.14)
    say(c, x, 0.24, "two wards, one basin")


def meeting(c, x):
    r, y = 0.51, 1.04
    at = [(x + 0.34 * np.cos(t), y + 0.34 * np.sin(t)) for t in np.radians((90, 210, 330))]
    for p in at:
        c.circle(p, r, fill=FAINT, color=None)
    t = np.linspace(0, 2 * np.pi, 361)
    pts = [(x, y)]
    ring = []
    for a in t:
        d = np.array([np.cos(a), np.sin(a)])
        far = min(-np.dot(np.array(pts[0]) - q, d) + np.sqrt(np.dot(np.array(pts[0]) - q, d) ** 2 - np.sum((np.array(pts[0]) - q) ** 2) + r * r) for q in map(np.array, at))
        ring.append(np.array(pts[0]) + far * d)
    c.polygon(ring, fill=RED, color=None)
    for p in at:
        c.circle(p, r, fill=None, color="ink", width=1.0)
    say(c, x, y + 0.56, "microbe")
    say(c, x - 0.46, y - 0.27, "host")
    say(c, x + 0.46, y - 0.27, "place")
    say(c, x, y, "harm", color="white")


def road(c, x):
    person(c, x - 0.56, 0.62, 1.0)
    person(c, x + 0.56, 0.62, 1.0)
    c.arrow((x - 0.34, 1.10), (x - 0.06, 1.10), width=1.6)
    c.path([(x + 0.06, 1.10), (x + 0.34, 1.10)], color="muted", width=1.2, dash="dashed")
    bar(c, x, 1.10, 0.62, 0.08)
    say(c, x, 0.24, "one bar is enough")


@figure("b1-14-summary", size=(W, H), aspect="equal",
        alt="Three panels. A cause: two lines for two wards run apart and meet again behind an upright line with a basin. A meeting: three circles named microbe, host and place overlap, "
            "and the middle field is coloured and has the word harm. A road: two persons with a road between them, and a bar that blocks it.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("A cause", "A meeting", "A road"), (cause, meeting, road), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
