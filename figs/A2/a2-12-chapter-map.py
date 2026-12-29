"""A2, Chapter 12, fig:a2-12-chapter-map. The seven sections in three groups, with a small picture in each box."""

import numpy as np

from _a2_12 import AIR, FAINT, PLASMA, RED, SOFT, WALL, WATER, blood, breath, chest, closed, disc, head, line, number, oval, rect, say, w
from bhb.figlib import figure

ALT = ("A map with seven numbered boxes in three groups. Air: 1 what pulls, 2 how much, 3 a soap. Gases: 4 a thin wall, 5 load and unload, 6 the road back. Pace: 7 who sets it. "
       "Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
W, H = w(1), 3.55
BW, BH = 1.38, 0.98
X = (0.02, 1.90, 3.78)


def group(c, x, y0, y1, name):
    rect(c, x, y0, x + 1.50, y1, fill=FAINT, color="muted", width=0.7)
    head(c, x + 0.75, y1 - 0.14, name)


def box(c, x, y, n, words):
    rect(c, x, y, x + BW, y + BH, fill="white")
    number(c, x + 0.14, y + BH - 0.14, n)
    say(c, x + BW / 2, y + 0.13, words)


@figure("a2-12-chapter-map", size=(W, H), alt=ALT)
def chart(c):
    c.view(0, W, 0, H)
    c.scale_for = lambda width, height: (2.54, 2.54)
    rows = (2.20, 1.15, 0.10)
    group(c, X[0], 0.04, 3.46, "air")
    group(c, X[1], 0.04, 3.46, "gases")
    group(c, X[2], 1.09, 2.41, "pace")
    names = (("what pulls", "how much", "a soap"), ("a thin wall", "load and unload", "the road back"))
    for g in (0, 1):
        for k, y in enumerate(rows):
            box(c, X[g] + 0.06, y, 1 + k + 3 * g, names[g][k])
    box(c, X[2] + 0.06, rows[1], 7, "who sets it")
    # 1 a chest and the way of the dome
    x, y = X[0] + 0.72, rows[0]
    chest(c, x, y + 0.19, 0.80, low=0.0)
    c.path([(x + 0.42, y + 0.56), (x + 0.42, y + 0.26)], width=1.4, color="accent", arrow="->")
    # 2 a trace
    x, y = X[0] + 0.32, rows[1] + 0.52
    pts = []
    for u in np.linspace(0, 5, 400):
        v = 0.10 * breath(u)
        if 2 < u < 3:
            v = 0.32 * breath(u)
        elif 3 <= u < 4:
            v = -0.18 * breath(u)
        pts.append((x + 0.195 * u, y + v))
    c.path(pts, color="accent", width=1.7)
    # 3 a sac with its film
    x, y = X[0] + 0.76, rows[2] + 0.56
    c.circle((x, y), 0.30, fill=WATER, color="ink", width=1.0)
    c.circle((x, y), 0.255, fill="white", color=None)
    for a in np.linspace(0, 2 * np.pi, 19)[:-1]:
        u = np.array([np.cos(a), np.sin(a)])
        for d in (-0.10, 0.10):
            v = np.array([np.cos(a + d), np.sin(a + d)])
            c.path([(x + 0.225 * u[0], y + 0.225 * u[1]), (x + 0.16 * v[0], y + 0.16 * v[1])], color="accent", width=0.7)
        c.circle((x + 0.235 * u[0], y + 0.235 * u[1]), 0.025, fill="accent", color=None)
    # 4 a wall between air and blood
    x, y = X[1] + 0.06, rows[0] + 0.30
    rect(c, x + 0.35, y, x + 0.72, y + 0.52, fill=AIR, color=None)
    rect(c, x + 0.80, y, x + 1.20, y + 0.52, fill=PLASMA, color=None)
    rect(c, x + 0.72, y, x + 0.80, y + 0.52, fill=WALL, color="ink", width=0.7)
    c.polygon([(x + 0.98, y), (x + 0.94, y + 0.14), (x + 0.94, y + 0.38), (x + 0.98, y + 0.52), (x + 1.20, y + 0.52), (x + 1.20, y)], fill=RED, color=None)
    c.path([(x + 0.50, y + 0.26), (x + 1.07, y + 0.26)], width=1.4, color="ink", arrow="->")
    # 5 the curve
    x, y = X[1] + 0.42, rows[1] + 0.30
    c.path([(x, y + 0.50), (x, y), (x + 0.80, y)], width=0.9)
    c.path([(x + 0.80 * p / 100, y + 0.46 * blood(p)) for p in np.linspace(0, 100, 120)], color="accent", width=1.8)
    # 6 a red cell between a muscle and the air
    x, y = X[1] + 0.79, rows[2] + 0.54
    disc(c, x, y, 0.20)
    c.path([(x - 0.46, y), (x - 0.22, y)], width=1.4, arrow="->")
    c.path([(x + 0.22, y), (x + 0.46, y)], width=1.4, arrow="->")
    # 7 a head from the side with the clock in the neck
    x, y = X[2] + 0.62, rows[1] + 0.27
    q = lambda pts: [(x + a, y + b) for a, b in pts]
    face = closed_line(q([(-0.13, 0.00), (-0.13, 0.12), (-0.21, 0.24), (-0.22, 0.42), (-0.10, 0.57), (0.08, 0.57), (0.17, 0.46), (0.17, 0.36), (0.235, 0.27), (0.18, 0.245), (0.18, 0.17), (0.12, 0.125), (0.05, 0.12), (0.05, 0.00)]))
    c.polygon(face, fill=SOFT, color="ink", width=1.0)
    c.polygon(oval(x - 0.02, y + 0.42, 0.15, 0.105), fill="white", color="ink", width=0.7)
    line(c, *q([(-0.03, 0.33), (-0.045, 0.24), (-0.055, 0.12), (-0.055, 0.0)]), width=2.4)
    c.circle((x - 0.045, y + 0.245), 0.042, fill="accent", color="ink", width=0.7)
    c.path([(x + 0.29 + 0.13 * u, y + 0.20 + 0.16 * breath(u)) for u in np.linspace(0, 2.6, 160)], color="accent", width=1.5)
    for a in (0, 1):
        c.path([(X[a] + 1.53, 1.75), (X[a + 1] - 0.03, 1.75)], width=1.6, arrow="->")


def closed_line(pts):
    from bhb.figlib.bio import shape as sh
    return sh.spline(pts, 6)
