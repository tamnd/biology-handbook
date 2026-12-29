"""P1, Chapter 16, fig:p1-16-moss-dye (section 2). A moss with its cuticle and one without it, in a blue dye, after Renault and others (2017)."""

import numpy as np

from _p1_16 import FLESH, LEAF, SOFT, head, lead, leaf, oval, say, w
from bhb.figlib import MARK, figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
DYE = tint("water", 0.72)
BLUE = tint("water", 0.35)


def dish(c, x, y):
    """A flat glass dish with dye, seen from above."""
    c.circle((x, y), 0.80, fill="white", color="ink", width=1.2)
    c.circle((x, y), 0.75, fill=DYE, color="ink", width=0.7)


def usual(c, x, y, tall=1.10):
    c.path([(x, y), (x, y + 0.9 * tall)], color="ink", width=2.4)
    for k in range(7):
        u = 0.06 + 0.76 * k / 6
        for m in (1, -1):
            leaf(c, (x, y + u * tall), 90 + m * (64 - 30 * u), 0.40 - 0.06 * u, 0.115, fill=LEAF, width=1.5)
    leaf(c, (x, y + 0.80 * tall), 90, 0.30, 0.10, fill=LEAF, width=1.5)


def changed(c, x, y):
    rs = np.random.RandomState(6)
    lumps = [(0.0, 0.10, 0.24, 0.17), (-0.15, 0.26, 0.20, 0.17), (0.15, 0.28, 0.17, 0.16), (0.0, 0.48, 0.18, 0.17)]
    whole = [(-0.10, -0.06), (-0.27, 0.07), (-0.38, 0.30), (-0.27, 0.43), (-0.22, 0.60), (-0.08, 0.66), (0.03, 0.74), (0.14, 0.66), (0.26, 0.56), (0.28, 0.42), (0.38, 0.26), (0.28, 0.08), (0.12, -0.06)]
    p = np.array([x, y]) + sh.spline(whole, 8, closed=True)
    c.polygon(p, fill=BLUE, color="ink", width=0.8)
    for a, b, r, s in lumps:
        t = np.linspace(0.3, 2.4, 14)
        c.path(np.stack([x + a + r * 0.8 * np.cos(t), y + b + s * 0.8 * np.sin(t)], 1), color="ink", width=0.6)
    q = np.stack([x + rs.uniform(-0.33, 0.33, 260), y + rs.uniform(-0.02, 0.70, 260)], 1)
    c.stipple(q, 0.026, color="ink", clip=p, layer=MARK)


def cell(c, x, y, film):
    """One cell under the dye, much enlarged; film is the cuticle over it."""
    a, b = 0.86, 0.50
    low = y + (0.28 if film else 0.21)
    c.polygon([(x - a, low), (x + a, low), (x + a, y + 0.58), (x - a, y + 0.58)], fill=DYE, color=None)
    c.rounded_rect(x - a, y - b + 0.06, x + a, y + 0.21, 0.07, fill=SOFT, color="ink", width=1.0)
    c.rounded_rect(x - a + 0.09, y - b + 0.15, x + a - 0.09, y + 0.12, 0.07, fill=FLESH if film else BLUE, color="ink", width=0.6)
    if not film:
        rs = np.random.RandomState(2)
        c.stipple(np.stack([x + rs.uniform(-a + 0.16, a - 0.16, 60), y + rs.uniform(-0.28, 0.06, 60)], 1), 0.030, layer=MARK)
    c.stipple(np.stack([x + np.linspace(-a + 0.06, a - 0.06, 15), y + 0.50 + 0.04 * (np.arange(15) % 2)], 1), 0.030, layer=MARK)
    if film:
        c.polygon([(x - a, y + 0.215), (x + a, y + 0.215), (x + a, y + 0.285), (x - a, y + 0.285)], fill="ink", color=None)
    for u in (-0.5, 0.0, 0.5):
        if film:
            c.path([(x + u, y + 0.47), (x + u, y + 0.36)], color="ink", width=1.3)
            c.path([(x + u - 0.09, y + 0.35), (x + u + 0.09, y + 0.35)], color="ink", width=1.6)
        else:
            c.arrow((x + u, y + 0.47), (x + u, y - 0.08), color="ink", width=1.3)


@figure("p1-16-moss-dye", size=(W, H), aspect="equal",
        alt="Two glass dishes with blue dye side by side. Left, the usual moss: a small shoot with separate narrow leaves, green, with a dark outline that stands for the "
            "cuticle. Right, the changed moss: a short shoot whose leaves have grown together into lumps, filled with blue and marked with dots. Below, two enlarged cells: "
            "on the left the dye stops at a film above the cell, on the right it goes into the cell.")
def dye(c):
    c.view(0, W, 0, H)
    xa, xb, y = 1.05, W - 1.05, 2.42
    head(c, xa, H - 0.10, "usual moss")
    head(c, xb, H - 0.10, "changed moss")
    dish(c, xa, y)
    dish(c, xb, y)
    usual(c, xa, y - 0.60)
    changed(c, xb, y - 0.36)
    m = W / 2
    say(c, m, 2.86, "dye")
    lead(c, (m - 0.37, 2.86), (xa + 0.60, 2.66))
    lead(c, (m + 0.37, 2.86), (xb - 0.60, 2.66))
    cell(c, xa, 0.60, True)
    cell(c, xb, 0.60, False)
    say(c, m, 1.08, "dye")
    lead(c, (m - 0.37, 1.08), (xa + 0.80, 1.06))
    lead(c, (m + 0.37, 1.08), (xb - 0.80, 1.06))
    say(c, m, 0.80, "cuticle")
    lead(c, (m - 0.30, 0.82), (xa + 0.86, 0.85))
    say(c, m, 0.42, "cell")
    lead(c, (m - 0.24, 0.42), (xa + 0.70, 0.42))
    lead(c, (m + 0.24, 0.42), (xb - 0.82, 0.42))
