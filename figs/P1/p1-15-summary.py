"""P1, Chapter 15, fig:p1-15-summary (summary.md). The chapter on one page: a few crops feed us, we use different organs,
and a loss of variety is a risk."""

import numpy as np

from _p1_15 import GREEN, GREY, PALE, STRAW, WALL, head, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.60
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]

ALT = ("Three panels. Food: three grains, rice, wheat and maize, over a bar filled to four tenths for the share of food "
       "energy they give. Fibre and wood: a cotton boll with a thread, a block of wood with tubes along it, and a "
       "twisted thread below them. Variety: a field of mixed rows beside a field of one kind with a dark patch of "
       "disease, and a mountain store of seeds.")


def food(c, x):
    grains = ((x - 0.52, 0.10, 0.055, "rice"), (x, 0.085, 0.14, "wheat"), (x + 0.54, 0.17, 0.165, "maize"))
    for gx, a, b, name in grains:
        c.polygon(oval(gx, 1.78, a, b), fill=tint(WALL, 0.5), color="ink", width=0.9)
        say(c, gx, 1.40, name)
    x0, x1, yb, h = x - 0.62, x + 0.62, 0.78, 0.12
    c.rounded_rect(x0, yb - h, x1, yb + h, 0.03, fill=PALE, color="ink", width=0.8)
    c.rounded_rect(x0, yb - h, x0 + 0.40 * (x1 - x0), yb + h, 0.03, fill=GREEN, color="ink", width=0.8)
    say(c, x, 0.44, "two fifths of")
    say(c, x, 0.26, "food energy")


def fibre(c, x):
    bx, by = x - 0.44, 1.74
    for u in (-0.11, 0.0, 0.11, 0.0):
        v = 0.09 if u == 0 else 0.0
        c.circle((bx + u, by + v), 0.12, fill="white", color="ink", width=0.9)
    for m in (-1, 1):
        c.spline([(bx - 0.20 * m, by - 0.14), (bx - 0.10 * m, by - 0.20), (bx, by - 0.17)], color=WALL, width=1.0)
    c.spline([(bx, by - 0.18), (bx + 0.07, by - 0.26), (bx - 0.02, by - 0.34)],
             color=tint("ink", 0.55), width=1.0)
    say(c, bx, 1.24, "cotton")

    wx, wy = x + 0.40, 1.74
    front = [(wx - 0.24, wy - 0.30), (wx + 0.24, wy - 0.30), (wx + 0.24, wy + 0.10), (wx - 0.24, wy + 0.10)]
    c.polygon(front, fill=tint(WALL, 0.5), color="ink", width=0.9)
    c.polygon([(wx - 0.24, wy + 0.10), (wx - 0.14, wy + 0.24), (wx + 0.34, wy + 0.24), (wx + 0.24, wy + 0.10)],
              fill=tint(WALL, 0.3), color="ink", width=0.9)
    c.polygon([(wx + 0.24, wy - 0.30), (wx + 0.34, wy - 0.16), (wx + 0.34, wy + 0.24), (wx + 0.24, wy + 0.10)],
              fill=tint(WALL, 0.2), color="ink", width=0.9)
    for v in (-0.22, -0.14, -0.06, 0.02):
        c.segment((wx - 0.24, wy + v), (wx + 0.24, wy + v), color=tint(WALL, 0.1), width=0.5)
    say(c, wx, 1.24, "wood")

    # a twisted thread across the lower half, to fill the panel and recall the twist
    tx0, tx1, ty = x - 0.66, x + 0.66, 0.80
    xs = np.linspace(tx0, tx1, 60)
    ph = 10.0 * (xs - tx0)
    hwt = 0.05
    e1 = np.column_stack([xs, ty + hwt * np.cos(ph)])
    e2 = np.column_stack([xs, ty - hwt * np.cos(ph)])
    for i in range(len(xs) - 1):
        s = np.cos((ph[i] + ph[i + 1]) / 2)
        c.polygon([e1[i], e1[i + 1], e2[i + 1], e2[i]],
                  fill=tint(WALL, 0.55) if s >= 0 else tint(WALL, 0.3), color=None)
    c.spline(e1, color="ink", width=0.5)
    c.spline(e2, color="ink", width=0.5)
    say(c, x, 0.44, "a twisted thread")


def plot(c, cx, cy, kinds, patch=False):
    c.rounded_rect(cx - 0.30, cy - 0.22, cx + 0.30, cy + 0.22, 0.03, fill=tint("muted", 0.92), color=GREY, width=0.7)
    xs = np.linspace(cx - 0.22, cx + 0.22, 6)
    for i, gx in enumerate(xs):
        col = kinds[i % len(kinds)]
        c.segment((gx, cy - 0.16), (gx, cy + 0.16), color=col, width=1.6)
    if patch:
        c.polygon(oval(cx + 0.10, cy - 0.02, 0.11, 0.12), fill=tint("ink", 0.6), color=None)


def variety(c, x):
    plot(c, x - 0.44, 1.78, (GREEN, STRAW, tint("plastid", 0.3)))
    plot(c, x + 0.44, 1.78, (GREEN,), patch=True)
    say(c, x - 0.44, 1.42, "mixed")
    say(c, x + 0.44, 1.42, "one kind")
    mx, my = x, 0.86
    c.polygon([(mx - 0.52, my - 0.28), (mx, my + 0.34), (mx + 0.52, my - 0.28)], fill=tint(WALL, 0.35), color="ink", width=0.9)
    c.rounded_rect(mx - 0.11, my - 0.28, mx + 0.11, my - 0.04, 0.02, fill=tint("muted", 0.85), color="ink", width=0.8)
    c.segment((mx, my - 0.28), (mx, my - 0.04), color=GREY, width=0.6)
    say(c, mx, 0.22, "seed store")


@figure("p1-15-summary", size=(W, H), aspect="equal", alt=ALT)
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("Food", "Fibre and wood", "Variety"), (food, fibre, variety), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
