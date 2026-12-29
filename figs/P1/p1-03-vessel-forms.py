"""P1, Chapter 3, fig:p1-03-vessel-forms (section 4). Four moments of a cell that becomes a vessel element. No scale."""

import numpy as np

from _p1_03 import GROUND, GROUND_LINE, WATER, box, nucleus, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.75
A, B = 0.30, 0.92                                   # half the width and half the height of the cell
SAC = tint("series1", 0.90)
SOFT = tint("series1", 0.55)


def rounded(x0, y0, x1, y1, r):
    from_ = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        t = np.radians(np.linspace(a, a + 90, 7))
        from_.append(np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], axis=1))
    return np.vstack(from_)


def neighbours(c):
    c.view(-0.62, 0.62, -1.06, 1.06)
    for m in (-1, 1):
        for y0, y1 in ((-1.0, 0.18), (0.20, 1.0)) if m < 0 else ((-1.0, -0.28), (-0.26, 1.0)):
            x0, x1 = sorted((m * (A + 0.03), m * (A + 0.21)))
            c.polygon(rounded(x0, y0, x1, y1, 0.04), fill=GROUND, color=GROUND_LINE, width=0.9)
            c.polygon(rounded(x0 + 0.05, y0 + 0.08, x1 - 0.05, (y0 + y1) / 2 - 0.02, 0.03), fill="white", color=GROUND_LINE, width=0.5)
            nucleus(c, (x0 + x1) / 2, (y0 + y1) / 2 + 0.16 * (y1 - y0), 0.042, 0.055)


def bands(c, fill, edge="series1"):
    for y in np.linspace(-0.72, 0.72, 7):
        for m in (-1, 1):
            q = sh.spline([(m * A, y + 0.055), (m * (A - 0.055), y + 0.035), (m * (A - 0.055), y - 0.035), (m * A, y - 0.055)], 6)
            c.polygon(q, fill=fill, color=edge, width=0.7)
        c.polygon(box(-A + 0.055, y - 0.030, A - 0.055, y + 0.030), fill=fill, color=None)
        for s in (-0.032, 0.032):
            c.segment((-A + 0.055, y + s), (A - 0.055, y + s), color=edge, width=0.6)


def cell(c):
    c.polygon(rounded(-A, -B, A, B, 0.07), fill=tint("muted", 0.82), color="ink", width=1.0)


@figure("p1-03-vessel-forms", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels in a row, each with one upright cell between narrow neighbours. Panel a: a young cell with a thin wall, a nucleus and a large pale vacuole. "
            "Panel b: the same cell with seven thick bands across its wall, still with nucleus and vacuole. Panel c: the vacuole has torn, its outline is broken, "
            "and the nucleus lies in pieces. Panel d: the cell is empty, the bands are dark, the top and bottom walls are open, and a thin arrow for water runs "
            "through. The neighbours still have their nuclei.")
def forms(a, b, d, e):
    for c, name in ((a, "a young cell"), (b, "bands of wall"), (d, "vacuole bursts"), (e, "an empty pipe")):
        neighbours(c)
        c.caption = name
    # a
    cell(a)
    a.polygon(rounded(-A + 0.06, -B + 0.07, A - 0.06, 0.40, 0.10), fill=SAC, color="ink", width=0.8)
    nucleus(a, 0.0, 0.60, 0.15, 0.085)
    # b: the bands lie on the wall in front, and the contents are seen between them
    cell(b)
    b.polygon(rounded(-A + 0.06, -B + 0.07, A - 0.06, 0.40, 0.10), fill=SAC, color="ink", width=0.8)
    nucleus(b, 0.0, 0.60, 0.15, 0.080)
    bands(b, SOFT)
    # c
    cell(d)
    rs = sh.rng("p1-03-torn")
    q = rounded(-A + 0.07, -B + 0.08, A - 0.07, 0.40, 0.10)
    q = sh.resample(q, n=80, closed=True) + rs.uniform(-0.010, 0.010, (80, 2))
    for i, j in ((3, 15), (21, 30), (37, 47), (53, 62), (68, 77)):
        d.path(q[i:j], color="ink", width=1.0)
    for x, y, s in ((-0.07, 0.62, 0.050), (0.06, 0.66, 0.038), (0.03, 0.57, 0.030), (-0.02, 0.70, 0.022), (0.12, 0.59, 0.022)):
        d.polygon(sh.blob(s, s * 0.8, 0.12, rs=rs, n=14) + (x, y), fill=tint("ink", 0.50), color="ink", width=0.5)
    for x, y in rs.uniform((-0.2, -0.8), (0.2, 0.45), (22, 2)):
        d.circle((x, y), 0.012, fill=tint("ink", 0.40), color=None)
    bands(d, SOFT)
    # d
    e.polygon(box(-A, -B, A, B), fill=WATER, color=None)
    for m in (-1, 1):
        e.segment((m * A, -B), (m * A, B), color="ink", width=1.0)
        for s in (-1, 1):
            e.segment((m * A, s * B), (m * (A - 0.09), s * B), color="ink", width=2.0)
    bands(e, "series1")
    e.arrow((0, -1.04), (0, 1.04), color="ink", width=1.3)
