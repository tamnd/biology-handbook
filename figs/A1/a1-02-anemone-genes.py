"""A1, Chapter 2, fig:a1-02-anemone-genes (section 2). Where the genes work in a young Nematostella, after Finnerty and co-workers 2004: the group anthox1a,
anthox7 and anthox8 in the inner layer of the body wall on one side, dpp in the outer layer of the throat on the other side."""

import math

import numpy as np

from _a1_02 import say, w
from _layers import INNER, OUTER, oval
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1
HOX, DPP = "ink", "series2"


def band(c, pts, kind):
    """The mark of a gene at work: a black line for the Hox genes, a double line for dpp."""
    if kind == "hox":
        c.spline(pts, color="ink", width=4.6)
    else:
        c.spline(pts, color="ink", width=5.2)
        c.spline(pts, color="white", width=2.4)


@figure("a1-02-anemone-genes", size=(W, H), aspect="equal",
        alt="Two cuts through a young sea anemone. Panel a, along the body: a column with tentacles and a mouth at the top, a throat that hangs into the gut, "
            "and a foot at the bottom. An arrow shows the main axis from mouth to foot. A black line for the Hox genes lies in the inner layer on the left "
            "side of the body wall, and a double line for dpp lies on the right side of the throat. Panel b, across the throat: a round body wall, an oval throat and "
            "eight walls between them. The black line lies on the left in the body wall, the double line on the right in the throat. "
            "One dashed mirror line runs from left to right.")
def genes(c):
    c.view(0, W, 0, H)
    say(c, 1.40, H - 0.12, "(a)~cut along the body")
    say(c, 3.98, H - 0.12, "(b)~cut across the throat")
    # a: along
    x, top, low = 1.40, 2.22, 0.34
    for m in (1, -1):
        for d, tip in ((0.30, 0.62), (0.16, 0.30)):
            c.spline([(x + m * d, top - 0.02), (x + m * (d + 0.10), top + 0.24), (x + m * tip, top + 0.50)], color=OUTER, width=5.0, cap="round")
    wall = np.array([(0.46, top), (0.50, 1.6), (0.48, 0.9), (0.36, 0.45), (0.0, low)])
    out = sh.spline(np.vstack([wall, (wall[:-1] * (-1, 1))[::-1]]), 10)
    c.polygon(out + (x, 0), fill=OUTER, color="ink", width=0.8)
    mid = sh.offset(out, -0.07) if sh.area(out) > 0 else sh.offset(out, 0.07)
    mid[:, 1] = np.minimum(mid[:, 1], top - 0.07)
    c.polygon(mid + (x, 0), fill=INNER, color="ink", width=0.4)
    gut = sh.offset(mid, -0.07) if sh.area(mid) > 0 else sh.offset(mid, 0.07)
    gut[:, 1] = np.minimum(gut[:, 1], top - 0.14)
    c.polygon(gut + (x, 0), fill="white", color="ink", width=0.6)
    for m in (1, -1):
        c.polygon(np.array([(m * 0.08, top + 0.0), (m * 0.08, 1.52), (m * 0.15, 1.46), (m * 0.22, 1.52), (m * 0.22, top - 0.14), (m * 0.15, top - 0.07)]) + (x, 0), fill=INNER, color="ink", width=0.5)
        c.polygon(np.array([(m * 0.08, top + 0.0), (m * 0.08, 1.52), (m * 0.15, 1.46), (m * 0.15, top - 0.07)]) + (x, 0), fill=OUTER, color="ink", width=0.5)
    c.polygon(np.array([(-0.08, top + 0.03), (-0.08, 1.54), (0.08, 1.54), (0.08, top + 0.03)]) + (x, 0), fill="white", color=None)
    band(c, [(x - 0.395, 1.72), (x - 0.395, 1.35), (x - 0.375, 1.0), (x - 0.335, 0.80)], "hox")
    band(c, [(x + 0.115, 2.06), (x + 0.115, 1.60)], "dpp")
    c.path([(x + 0.02, 2.0), (x + 0.02, 1.98)], color="white", width=0.1)
    c.path([(x - 0.42, 1.2), (x - 0.60, 1.2)], color="ink", width=0.6)
    say(c, x - 0.62, 1.29, r"\textit{Hox}", pos="left")
    say(c, x - 0.62, 1.11, "genes", pos="left")
    c.path([(x + 0.14, 1.80), (x + 0.60, 1.80)], color="ink", width=0.6)
    say(c, x + 0.62, 1.80, r"\textit{dpp}", pos="right")
    say(c, x + 0.62, 1.12, "gut", pos="right")
    c.path([(x + 0.60, 1.12), (x + 0.16, 1.12)], color="ink", width=0.6)
    say(c, x, 2.72, "mouth")
    c.path([(x, 2.62), (x, 2.20)], color="ink", width=0.6)
    c.arrow((0.17, 2.28), (0.17, 0.36), width=1.1)
    say(c, 0.27, 2.36, "main axis", pos="right")
    say(c, x, 0.14, "foot")
    # b: across
    x, y, r = 3.98, 1.42, 0.98
    c.polygon(oval(x, y, r), fill=OUTER, color="ink", width=0.8)
    c.polygon(oval(x, y, r - 0.09), fill=INNER, color="ink", width=0.4)
    c.polygon(oval(x, y, r - 0.19), fill="white", color="ink", width=0.6)
    a, b = 0.40, 0.24
    for deg in (22, 67, 113, 158):
        for m in (1, -1):
            t = m * math.radians(deg)
            p = np.array([x + a * math.cos(t), y + b * math.sin(t)])
            q = np.array([x + (r - 0.15) * math.cos(t), y + (r - 0.15) * math.sin(t)])
            c.segment(p, q, color="ink", width=3.6)
            c.segment(p, q, color=INNER, width=2.6)
            # the muscle on one face, turned to the same side above and below the mirror
            d = (q - p) / np.hypot(*(q - p))
            n = np.array([-d[1], d[0]]) * m
            o = p + (q - p) * 0.55 + n * 0.045
            c.polygon(np.array([o - d * 0.10, o - d * 0.05 + n * 0.05, o + d * 0.05 + n * 0.05, o + d * 0.10]), fill="ink", color=None)
    c.polygon(oval(x, y, a, b), fill=INNER, color="ink", width=0.5)
    c.polygon(oval(x, y, a - 0.06, b - 0.06), fill=OUTER, color="ink", width=0.4)
    c.polygon(oval(x, y, a - 0.15, b - 0.14), fill="white", color="ink", width=0.6)
    t = np.radians(np.linspace(148, 212, 20))
    band(c, np.stack([x + (r - 0.14) * np.cos(t), y + (r - 0.14) * np.sin(t)], axis=1), "hox")
    t = np.radians(np.linspace(-48, 48, 14))
    band(c, np.stack([x + (a - 0.105) * np.cos(t), y + (b - 0.10) * np.sin(t)], axis=1), "dpp")
    c.path([(x - 1.18, y), (x + 1.18, y)], color="ink", width=1.0, dash="dashed")
    say(c, x, 0.14, "one mirror")
