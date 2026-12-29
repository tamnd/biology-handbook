"""E4, Chapter 5, fig:e4-05-guest-strip. How a guest becomes a part, in the four steps of mech:e4-05-guest-to-organelle. A drawing
of the idea, not to scale. The order of the steps rests on living pairs (nowack2008, nowack2012, coale2024)."""

import math

import numpy as np

from _e4_05 import GREEN, w
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:e4-05-guest-to-organelle
W, H = w(1), 3.5
GENE = "series5"


def rod(c, x, y, turn=0, ring=1.0, gene=False, k=1.0, pinch=False):
    """The guest: a green rod with a ring of DNA. ring is the size of the ring, gene draws a piece of it in colour."""
    t = math.radians(turn)
    a, b = 0.25 * k, 0.115 * k

    def at(u, v):
        return (x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t))

    pts = [at(-a, 0), at(-0.85 * a, 0.8 * b), at(-0.45 * a, b), at(0, 0.45 * b if pinch else b), at(0.45 * a, b), at(0.85 * a, 0.8 * b), at(a, 0),
           at(0.85 * a, -0.8 * b), at(0.45 * a, -b), at(0, -0.45 * b if pinch else -b), at(-0.45 * a, -b), at(-0.85 * a, -0.8 * b)]
    c.spline(pts, color=GREEN, width=1.2, closed=True, fill=tint(GREEN, 0.72))
    for s in ((-0.5, 0.5) if pinch else (0,)):
        q = 0.45 if pinch else 1.0
        o = [at(s * a + 0.62 * a * ring * q * math.cos(u), 0.55 * b * ring * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 24)]
        c.path(o, color="ink", width=0.9, closed=True)
        if gene:
            c.path([at(0.62 * a * ring * math.cos(u), 0.55 * b * ring * math.sin(u)) for u in np.linspace(0.6, 2.2, 8)], color=GENE, width=2.4)


def cell(c, x, y, rx=1.02, ry=0.50, dent=None):
    n = 40
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + 0.025 * math.sin(3 * t + 1)
        if dent is not None:
            d = (t - math.radians(dent) + math.pi) % (2 * math.pi) - math.pi
            r -= 0.40 * math.exp(-(d / 0.20) ** 2)
        pts.append((x + rx * r * math.cos(t), y + ry * r * math.sin(t)))
    c.spline(pts, color="membrane", width=1.4, closed=True, fill=tint("membrane", 0.88))


def nucleus(c, x, y, gene=False):
    c.circle((x, y), 0.23, color="series1", width=1.2, fill=tint("series1", 0.85))
    t = np.linspace(0, 1, 40)
    line = [(x - 0.16 + 0.32 * u, y + 0.09 * math.sin(4 * math.pi * u)) for u in t]
    c.path(line, color="ink", width=1.0)
    if gene:
        c.path(line[14:26], color=GENE, width=2.6)


@figure("e4-05-guest-strip", size=(W, H), aspect="equal",
        alt="Four panels. 1: a green rod with a ring of DNA lies in a pocket at the edge of a cell with a nucleus. 2: the cell holds four "
            "rods, one of them dividing, and two arrows show a trade. 3: a coloured piece of the ring moves to the nucleus. 4: the piece is "
            "part of the DNA of the nucleus, small dots go from the nucleus to the rod, and the ring of the rod is tiny.")
def guest_strip(c):
    c.view(0, W, 0, H)
    X, Y = (1.26, 4.02), (2.66, 0.86)
    words = ("taken in", "kept, and it divides", "genes lost and moved", "tied for good")
    for k in range(4):
        x, y = X[k % 2], Y[k // 2]
        c.text((x - 1.18, y + 0.70), rf"\textbf{{{k + 1}}}", pos="right")
        c.text((x - 1.02, y + 0.70), words[k], pos="right")
        cell(c, x, y, dent=0 if k == 0 else None)
        nucleus(c, x - 0.52, y + 0.02, gene=k == 3)
        if k == 0:
            rod(c, x + 0.90, y)
            c.text((x + 0.52, y - 0.64), "guest", pos="center")
            c.segment((x + 0.66, y - 0.54), (x + 0.86, y - 0.13), color="ink", width=0.5)
            c.text((x - 0.52, y - 0.64), "nucleus", pos="center")
            c.segment((x - 0.52, y - 0.53), (x - 0.52, y - 0.22), color="ink", width=0.5)
        if k == 1:
            rod(c, x + 0.10, y + 0.27, 8)
            rod(c, x + 0.60, y + 0.14, -25)
            rod(c, x + 0.52, y - 0.22, 15, pinch=True, k=1.12)
            rod(c, x - 0.04, y - 0.28, -8)
            c.arrow((x + 0.24, y + 0.10), (x + 0.24, y - 0.12), color="ink", width=0.9)
            c.arrow((x + 0.12, y - 0.12), (x + 0.12, y + 0.10), color="ink", width=0.9)
            c.text((x + 0.10, y - 0.64), "food for shelter", pos="center")
        if k == 2:
            rod(c, x + 0.52, y, 0, ring=0.85, gene=True, k=1.25)
            c.path([(x + 0.10, y + 0.17), (x + 0.02, y + 0.20), (x - 0.06, y + 0.17)], color=GENE, width=2.6)
            c.arrow((x + 0.17, y + 0.02), (x - 0.24, y + 0.02), color="ink", width=1.1)
            c.text((x + 0.02, y - 0.64), "a gene goes to the nucleus", pos="center")
        if k == 3:
            rod(c, x + 0.56, y, 0, ring=0.40, k=1.25)
            c.arrow((x - 0.24, y + 0.02), (x + 0.20, y + 0.02), color="ink", width=1.1)
            for i in range(4):
                c.circle((x - 0.16 + 0.10 * i, y + 0.12), 0.026, color=GENE, width=0.4, fill=GENE)
            c.text((x + 0.02, y - 0.64), "its protein comes back", pos="center")
    c.arrow((2.50, Y[0]), (2.80, Y[0]), color="muted", width=1.6)
    c.arrow((2.50, Y[1]), (2.80, Y[1]), color="muted", width=1.6)
