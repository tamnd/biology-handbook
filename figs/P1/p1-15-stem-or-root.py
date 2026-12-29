"""P1, Chapter 15, fig:p1-15-stem-or-root (03-a-stem-and-a-root-in-one-basket.md). Two stores in the soil: (a) the
potato, a swollen stem tip with eyes; (b) the sweet potato, a thick root with side roots and no eyes."""

import numpy as np

from _p1_15 import head, lead, say, tuft_roots, w, GREEN, GREY, STRAW, WALL
from bhb.figlib import tint
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
SOIL = 2.05

ALT = ("Two panels. (a) Potato: a leafy plant above the soil line; below it the old seed tuber, thin underground stems "
       "leaving the stem base sideways, and round tubers at their ends. One large tuber shows eyes, each a dent with a "
       "curved leaf scar and a bud, set in a spiral, and the scar of the underground stem at one end. (b) Sweet "
       "potato: a creeping shoot with heart shaped leaves above the soil line and a tuft of roots below, two of them "
       "thick and pointed at both ends. One large storage root shows side roots in rows and no eyes.")


def soil(c, x0, x1):
    c.segment((x0, SOIL), (x1, SOIL), color=GREY, width=1.0)
    for x in np.linspace(x0 + 0.1, x1 - 0.1, 9):
        c.segment((x, SOIL), (x - 0.06, SOIL - 0.08), color=GREY, width=0.5)


def leaf(c, base, tip, s, fill=GREEN):
    base = np.asarray(base, float)
    tip = np.asarray(tip, float)
    d = tip - base
    L = float(np.hypot(d[0], d[1]))
    ang = np.degrees(np.arctan2(d[1], d[0]))
    blob = sh.blob(L / 2, 0.32 * L, rough=0, n=40)
    mid = (base + tip) / 2
    pts = sh.place(blob, (mid[0], mid[1]), ang, 1.0, False)
    c.polygon(pts, fill=fill, color="ink", width=0.6)
    # the midrib, kept inside the blade
    c.segment(tuple(base), tuple(mid + 0.82 * d / 2), color=tint(GREEN, 0.3), width=0.5)


def heart(c, cx, cy, s, ang):
    p = np.array([(0, -1.0), (0.7, 0.2), (0.55, 0.85), (0.15, 0.5), (0, 0.65),
                  (-0.15, 0.5), (-0.55, 0.85), (-0.7, 0.2), (0, -1.0)])
    pts = sh.place(sh.spline(p, 8), (cx, cy), ang, s, False)
    c.polygon(pts, fill=GREEN, color="ink", width=0.6)


def tuber(c, cx, cy, a, b, ang=0.0, fill=None):
    pts = sh.place(sh.blob(a, b, rough=0.02, n=48), (cx, cy), ang, 1.0, False)
    c.polygon(pts, fill=fill or tint(WALL, 0.5), color="ink", width=0.9)


def potato(c):
    soil(c, 0.25, 2.55)
    # the plant above the soil
    base = (1.05, SOIL)
    c.spline([base, (1.0, SOIL + 0.4), (1.1, SOIL + 0.95)], color=GREEN, width=2.2, cap="round")
    for t, s in ((0.35, 1.0), (0.6, 1.0), (0.85, 0.9)):
        y = SOIL + 0.95 * t
        x = 1.0 + 0.1 * t
        leaf(c, (x, y), (x - 0.33, y + 0.20), s)
        leaf(c, (x, y), (x + 0.33, y + 0.20), s)
    # a short underground stem below the soil
    c.spline([(1.05, SOIL), (1.04, 1.80), (1.05, 1.55)], color=STRAW, width=1.4, cap="round")
    # the old seed tuber, shrivelled, at the stem base
    tuber(c, 0.86, SOIL - 0.18, 0.13, 0.08, ang=18, fill=GREY)
    c.spline([(1.0, SOIL - 0.08), (0.95, SOIL - 0.14), (0.90, SOIL - 0.17)], color=STRAW, width=0.8)
    say(c, 0.58, SOIL - 0.32, "seed tuber", pos="left", color="ink")
    lead(c, (0.70, SOIL - 0.30), (0.80, SOIL - 0.21))
    # thin stolons leaving the underground stem sideways, round tubers at their ends
    for (sx0, sy0, ex, ey, a, b) in ((1.0, 1.66, 0.54, 1.46, 0.17, 0.13),
                                     (1.09, 1.70, 1.62, 1.55, 0.16, 0.12),
                                     (1.09, 1.60, 1.88, 1.22, 0.15, 0.11)):
        c.spline([(sx0, sy0), ((sx0 + ex) / 2, (sy0 + ey) / 2 - 0.05), (ex, ey)],
                 color=STRAW, width=1.0, cap="round")
        tuber(c, ex, ey, a, b, ang=12)
    # one large tuber at the bottom, on its own stolon, with eyes in a spiral
    bx, by, A, B = 1.35, 0.82, 0.52, 0.34
    c.spline([(1.05, 1.55), (1.14, 1.20), (bx - A + 0.08, by + 0.14)], color=STRAW, width=1.1, cap="round")
    tuber(c, bx, by, A, B, ang=-8)
    # stolon scar at the attached end
    c.circle((bx - A + 0.06, by + 0.07), 0.04, fill=GREY, color="ink", width=0.5)
    # eyes along a spiral from the far (bud) end
    for i in range(6):
        t = i / 5
        ex = bx - A * 0.62 + 1.2 * A * t
        ey = by + 0.13 * np.sin(2.4 * np.pi * t + 0.4)
        c.arc((ex, ey - 0.02), 0.045, 190, 350, color="ink", width=0.7)
        c.circle((ex, ey + 0.04), 0.02, fill=GREEN, color="ink", width=0.5)
    say(c, bx + A + 0.02, by + 0.18, "eye", pos="right", color="ink")
    lead(c, (bx + A - 0.02, by + 0.13), (bx + 0.34, by + 0.06))


def sweet(c):
    soil(c, 2.75, 5.05)
    # a creeping shoot above the soil, with heart shaped leaves
    shoot = [(3.05, SOIL + 0.06), (3.5, SOIL + 0.14), (4.0, SOIL + 0.05), (4.6, SOIL + 0.16)]
    c.spline(shoot, color=GREEN, width=2.0, cap="round")
    for (lx, ly, ang) in ((3.35, SOIL + 0.42, 80), (3.85, SOIL + 0.34, 65), (4.35, SOIL + 0.46, 95)):
        c.segment((lx - 0.1, SOIL + 0.12), (lx, ly - 0.12), color=GREEN, width=0.7)
        heart(c, lx, ly, 0.26, ang)
    # thin roots run down from the shoot base and swell into storage roots
    base = (3.9, SOIL)
    bx, by = 3.95, 0.80
    for (sx, sy) in ((3.38, 1.52), (4.34, 1.56), (bx, by + 0.20)):
        c.spline([base, ((base[0] + sx) / 2, (base[1] + sy) / 2 + 0.12), (sx, sy)],
                 color=STRAW, width=0.8, cap="round")
    tuft_roots(c, 3.9, SOIL - 0.02, 0.4, n=6)
    # two thick storage roots, pointed at both ends
    for (sx, sy, sang, ss) in ((3.38, 1.52, 70, 0.34), (4.34, 1.56, 108, 0.30)):
        sp = sh.place(sh.spline([(-1, 0), (-0.4, 0.3), (0.4, 0.3), (1, 0),
                                 (0.4, -0.3), (-0.4, -0.3)], 10, closed=True),
                      (sx, sy), sang, ss, False)
        c.polygon(sp, fill=tint(WALL, 0.4), color="ink", width=0.8)
    # one large storage root, spindle shaped, with side roots in rows, no eyes
    pts = sh.place(sh.spline([(-1, 0), (-0.4, 0.42), (0.4, 0.42), (1, 0),
                              (0.4, -0.42), (-0.4, -0.42)], 10, closed=True),
                   (bx, by), 8, 0.62, False)
    c.polygon(pts, fill=tint(WALL, 0.4), color="ink", width=0.9)
    # side roots in rows, starting at the surface
    for xf in np.linspace(-0.65, 0.65, 5):
        x = bx + xf * 0.62
        hh = 0.24 * np.sqrt(max(0.0, 1.0 - (xf / 0.82) ** 2))
        for sgn in (1, -1):
            y = by + sgn * hh
            c.spline([(x, y), (x + 0.01, y + sgn * 0.10), (x - 0.01, y + sgn * 0.20)],
                     color=GREY, width=0.5, cap="round")
    say(c, bx + 0.70, by + 0.26, "storage root", pos="right", color="ink")
    lead(c, (bx + 0.66, by + 0.22), (bx + 0.30, by + 0.10))


@figure("p1-15-stem-or-root", size=(W, H), aspect="equal", alt=ALT)
def stem_or_root(c):
    c.view(0, W, 0, H)
    potato(c)
    sweet(c)
    c.segment((2.64, 0.2), (2.64, H - 0.2), color=tint("muted", 0.8), width=0.6)
    head(c, 0.35, H - 0.14, "(a)")
    head(c, 2.84, H - 0.14, "(b)")
