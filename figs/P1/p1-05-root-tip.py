"""P1, Chapter 5, fig:p1-05-root-tip (section 2). A young root cut lengthwise, tip down, with its zones. Few cells, not to scale."""

import numpy as np

from _p1_05 import GREY, PALE, XYLEM, grains, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.58
X, HALF, TIP, TOP = 1.95, 0.46, 0.42, 3.56
CAP = 0.34


def half(y):
    """Half of the width of the root body at the height y."""
    u = np.clip((np.asarray(y, float) - TIP) / 0.62, 0, 1)
    return HALF * np.sqrt(1 - (1 - u) ** 2)


def side(y, u):
    return np.array([X + u * float(half(y)), y])


@figure("p1-05-root-tip", size=(W, H), aspect="equal",
        alt="A young root cut lengthwise, tip down, between grains of soil. At the tip lies a cap of loose cells, some of which have rubbed off beside it. Behind the cap is a zone "
            "of small cells that divide, then a zone of cells that get longer, then a zone with root hairs on the skin and a strand in the middle. Far up a side root breaks out "
            "from the strand through the outer tissue.")
def root_tip(c):
    c.view(0, W, 0, H)
    grains(c, [(0.30, 3.02, 0.17), (0.92, 3.40, 0.13), (0.26, 2.42, 0.13), (1.18, 1.36, 0.17), (0.55, 1.62, 0.20), (0.98, 0.86, 0.19), (0.36, 0.98, 0.17), (1.28, 0.24, 0.14), (0.66, 0.38, 0.17),
               (2.30, 0.17, 0.12), (2.86, 0.34, 0.17), (2.74, 0.90, 0.16), (2.74, 1.42, 0.15), (3.05, 2.42, 0.14), (3.05, 1.86, 0.13)], "tip")
    # hairs
    for m in (1, -1):
        for k, y in enumerate(np.linspace(1.98, 2.72, 8)):
            if m > 0 and y > 2.70:
                continue
            a = side(y, m)
            s = 0.16 + 0.42 * min(1, (y - 1.90) / 0.35) - 0.05 * (k % 2)
            c.polygon(sh.tube(sh.spline([a - (m * 0.03, 0), a + (m * 0.5 * s, 0.015 * (-1) ** k), a + (m * s, -0.02 * (-1) ** k)], 8), 0.045), fill="white", color="ink", width=0.6)
    # side root on the right, from the strand
    c.polygon(sh.spline([(X + 0.10, 3.30), (X + 0.60, 3.20), (X + 0.95, 3.02), (X + 1.02, 2.93), (X + 0.92, 2.90), (X + 0.58, 3.02), (X + 0.10, 3.10)], 8, closed=True), fill="white", color="ink", width=1.0)
    ys = np.linspace(TIP, TOP, 120)
    out = np.vstack([[side(y, -1) for y in ys[::-1]], [side(y, 1) for y in ys]])
    c.polygon(out, fill="white", color="ink", width=1.1)
    # cells
    rows = [0.74]
    while rows[-1] < 1.18:
        rows.append(rows[-1] + 0.062)
    while rows[-1] < 1.88:
        rows.append(rows[-1] + 0.062 + 0.23 * (rows[-1] - 1.18) / 0.70)
    while rows[-1] < TOP - 0.1:
        rows.append(rows[-1] + 0.30)
    cols = np.linspace(-1, 1, 9)
    for u in cols[1:-1]:
        c.path([side(y, u) for y in np.linspace(0.66, TOP, 60)], color="ink", width=0.4)
    for i, (u0, u1) in enumerate(zip(cols[:-1], cols[1:], strict=True)):
        for j, y in enumerate(rows):
            s = y + (0.5 if i % 2 else 0.0) * ((rows[j + 1] - y) if j + 1 < len(rows) else 0.0)
            if s < TOP:
                c.path([side(s, u0), side(s, u1)], color="ink", width=0.4)
    # strand
    c.polygon([side(1.72, -0.12), side(1.60, 0), side(1.72, 0.12), side(TOP, 0.12), side(TOP, -0.12)], fill=XYLEM, color="ink", width=0.6)
    # the side root joins the strand and crosses the outer tissue
    q = sh.spline([(X + 0.05, 3.31), (X + 0.30, 3.28), (X + 0.60, 3.20), (X + 0.95, 3.02), (X + 1.02, 2.93), (X + 0.92, 2.90), (X + 0.58, 3.02), (X + 0.30, 3.08), (X + 0.05, 3.10)], 8, closed=True)
    c.polygon(q, fill="white", color="ink", width=1.0)
    c.polygon(sh.tube(sh.spline([(X, 3.205), (X + 0.35, 3.17), (X + 0.70, 3.06)], 8), 0.06), fill=XYLEM, color="ink", width=0.5)
    # cap
    v = np.linspace(-1, 1, 31)
    rim = [side(TIP + 0.16 + 0.42 * abs(q) ** 2.2, q) for q in v]
    low = [(X + 0.47 * np.sin(t), 0.60 - (CAP + 0.06) * np.cos(t)) for t in np.linspace(1.75, -1.75, 31)]
    c.polygon(np.vstack([rim, low]), fill=GREY, color="ink", width=1.0)
    rs = sh.rng("p1-05", "cap")
    for a, d in ((-62, 0.36), (-38, 0.35), (-14, 0.345), (12, 0.345), (36, 0.35), (60, 0.36), (-26, 0.22), (0, 0.215), (26, 0.22)):
        p = (X + d * 1.05 * np.sin(np.radians(a)), 0.58 - d * 0.90 * np.cos(np.radians(a)) + 0.02)
        c.polygon(sh.blob(0.062, 0.050, rough=0.05, rs=rs, n=20) + p, fill=PALE, color="ink", width=0.6)
    for p in ((1.46, 0.62), (1.40, 0.44), (2.48, 0.70), (2.52, 0.50), (1.62, 0.14)):
        c.polygon(sh.blob(0.062, 0.048, rough=0.05, rs=rs, n=20) + p, fill=PALE, color="ink", width=0.6)
    # zones
    z = 3.36
    for y0, y1, words in ((0.18, 0.62, "cap"), (0.70, 1.16, "cells divide"), (1.22, 1.88, "cells grow long"), (1.94, 2.80, "root hairs"), (2.88, 3.44, "side roots")):
        c.path([(z - 0.07, y0), (z, y0), (z, y1), (z - 0.07, y1)], color="ink", width=0.9)
        say(c, z + 0.10, (y0 + y1) / 2, words, pos="right")
