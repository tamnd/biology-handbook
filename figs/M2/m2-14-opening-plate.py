"""M2, Chapter 14, fig:m2-14-opening-plate. A cob of maize, 100 g of food to scale, and the rat that grew (Osborne and
Mendel 1914, rat 1900)."""

import math

import numpy as np
from _m2_14 import MAIZE, inch, lines
from bhb.figlib import bio, figure, tint

LAYERS = [("zein", 17, "#EACB85", None), ("milk without|its protein", 28, "water", 0.8), ("starch", 27, "muted", 0.88),
          ("fat", 27, "energy", 0.75)]
WEIGHT = [(23, 40.3), (43.4, 42), (60.5, 79.4), (85.8, 104.7), (91.5, 118)]


def cob(c, x, y, s=1.0):
    """A cob with its leaves pulled down; the grains sit in rows."""
    for side in (-1, 1):
        pts = [(x, y - 0.78 * s), (x + side * 0.42 * s, y - 0.5 * s), (x + side * 0.55 * s, y + 0.12 * s),
               (x + side * 0.3 * s, y - 0.18 * s), (x + side * 0.1 * s, y - 0.55 * s)]
        c.spline(pts, closed=True, fill=tint("plastid", 0.62), color="plastid", width=0.9)
    body = [(x + 0.27 * s * math.sin(t) * (1 - 0.35 * max(0, -math.cos(t)) ** 2), y - 0.72 * s * math.cos(t))
            for t in np.linspace(0, 2 * math.pi, 60, endpoint=False)]
    c.path(body, closed=True, fill="#F4E1B5", color=MAIZE, width=1.0)
    for k in range(15):
        yy = y + (-0.6 + 0.088 * k) * s
        t = math.acos(max(-1, min(1, -(yy - y) / (0.72 * s))))
        half = 0.27 * s * math.sin(t) * (1 - 0.35 * max(0, -math.cos(t)) ** 2) - 0.02
        for j in range(5):
            a = math.radians(-64 + 32 * j + 8 * (k % 2))
            xx = x + half * math.sin(a)
            c.path([(xx + 0.052 * s * math.cos(a) * math.cos(u), yy + 0.036 * s * math.sin(u)) for u in
                    np.linspace(0, 2 * math.pi, 12, endpoint=False)], closed=True, fill="#E6BF63", color=MAIZE, width=0.5)


@figure(
    "m2-14-opening-plate",
    size=(5.3, 2.75),
    alt=(
        "Left, a cob of maize. An arrow leads to a glass jar with 100 grams of food in layers to scale: 17 grams of zein,"
        " 28 of milk without its protein, 27 of starch and 27 of fat. On top lies one thin line in colour, 0.5 gram of lysine."
        " Right, a rat, and above it a curve of body weight that is flat and then climbs from the point where lysine was added."
    ))
def plate(c):
    inch(c)
    cob(c, 0.55, 1.3)
    c.text((0.55, 0.2), "maize")
    c.arrow((1.12, 1.3), (1.42, 1.3), color="muted", width=1.2)
    x0, x1, y, s = 1.52, 2.17, 0.42, 0.0185
    for words, g, tone, k in LAYERS:
        c.polygon([(x0, y), (x1, y), (x1, y + s * g), (x0, y + s * g)], fill=tint(tone, k) if k else tone, color=None)
        lines(c, (x1 + 0.08, y + s * g / 2), words, pos="right", align="left")
        y += s * g
    c.polygon([(x0, y), (x1, y), (x1, y + 0.022), (x0, y + 0.022)], fill="accent", color="accent", width=0.2)
    c.path([(x0 - 0.02, y + 0.2), (x0, y + 0.12), (x0, 0.42), (x1, 0.42), (x1, y + 0.12), (x1 + 0.02, y + 0.2)], width=1.2)
    c.text((x1 + 0.08, y + 0.02), "0.5 g of lysine", pos="right", color="accent")
    c.text(((x0 + x1) / 2, 0.2), "100 g of food")
    bio.mouse(c, at=(3.55, 0.4), long=0.86)
    ax, ay = 3.65, 1.28
    c.path([(ax, ay + 1.2), (ax, ay), (ax + 1.45, ay)], color="muted", width=1.0)
    pts = np.array([(ax + 0.05 + 1.35 * (d - 23) / 68.5, ay + 0.1 + 1.0 * (w - 40) / 78) for d, w in WEIGHT])
    c.path(pts[:2], width=1.7)
    c.path(pts[1:], color="accent", width=1.7)
    c.circle(pts[1], 0.035, n=20, fill="accent", color="accent", width=0.5)
    c.text((ax + 0.08, ay + 1.12), "weight", pos="right")
    c.text((ax + 1.45, ay - 0.12), "days", pos="left")
    c.text((4.35, 0.2), "the rat")
