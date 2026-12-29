"""P1, Chapter 5, fig:p1-05-air-channels (section 5). Air channels in a rice root: three cuts of the same root at three times, and the way of the air in the plant."""

import numpy as np

from _p1_05 import NET, SOFT, SOIL, WET, band, cells, head, oval, rice, rice_strand, rings, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.55
GAP = 0.09
BW = (W - 0.04 - 3 * GAP) / 4
LOW, TOP = 0.36, 2.20
R = 0.58
Y = 1.42
SPOKES = 9


def cut(c, x, step):
    c.polygon(oval(x, Y, R, n=72), fill="white", color="ink", width=1.0)
    n = 40
    for r0, r1 in ((R - 0.05, R), (R - 0.10, R - 0.05)):
        for k in range(n):
            c.polygon(band(x, Y, r0, r1, 360 / n * k, 360 / n * (k + 1), n=3), fill="white", color="ink", width=0.4)
    pts = rings(x, Y, 0.20, R - 0.105, 4, 18, "rice")
    q = cells(pts, wall=0.006, reach=1.05, k=0.3)
    ang = np.degrees(np.arctan2(pts[:, 1] - Y, pts[:, 0] - x)) % (360 / SPOKES)
    for p, cell, a in zip(pts, q, ang, strict=True):
        dying = 5.5 < a < 360 / SPOKES - 5.5
        if step == 0 or not dying:
            c.polygon(cell, fill=SOFT, color=NET, width=0.5)
        elif step == 1:
            c.polygon((cell - p) * 0.72 + p, fill="white", color="ink", width=0.5)
            s = 0.024
            for m in (1, -1):
                c.path([p + (-s, -m * s), p + (s, m * s)], color="ink", width=0.8)
    if step == 2:
        for k in range(SPOKES):
            c.polygon(band(x, Y, 0.215, R - 0.115, 360 / SPOKES * k + 5.5, 360 / SPOKES * (k + 1) - 5.5, n=9), fill="white", color=NET, width=0.8)
    rice_strand(c, x, Y, 0.18)


def plant(c, x0):
    x = x0 + BW / 2
    level, mud = 1.42, 1.22
    c.polygon([(x0, LOW), (x0 + BW, LOW), (x0 + BW, level), (x0, level)], fill=WET, color=None)
    c.polygon([(x0, LOW), (x0 + BW, LOW), (x0 + BW, mud), (x0, mud)], fill=SOIL, color=None)
    c.path([(x0, level), (x0 + BW, level)], color="water", width=1.1)
    rice(c, x, mud, 0.70, shoots=2, seed=5, spread=0.35)
    p = sh.spline([(x, mud + 0.02), (x + 0.05, 1.00), (x + 0.03, 0.75), (x + 0.06, 0.50)], 12)
    n = sh.normals(p)
    half = 0.085 * np.sqrt(np.clip((1 - np.linspace(0, 1, len(p))) * 6, 0, 1))[:, None]
    c.polygon(np.vstack([p + n * half, (p - n * half)[::-1]]), fill="white", color="ink", width=0.7)
    k = int(len(p) * 0.60)
    for s in (1, -1):
        c.path((p + s * n * half)[1:k], color="ink", width=2.6)
    c.arrow(tuple(p[2]), tuple(p[int(len(p) * 0.86)]), color="ink", width=1.2, dash="dashed")
    c.arrow((x + 0.40, 1.98), (x + 0.09, 1.50), color="ink", width=1.2, dash="dashed")
    q = p[int(len(p) * 0.86)]
    for s in (1, -1):
        c.arrow((q[0] + s * 0.08, q[1]), (q[0] + s * 0.28, q[1] - 0.04), color="ink", width=0.9, dash="dashed")


@figure("p1-05-air-channels", size=(W, H), aspect="equal",
        alt="Four panels. Panel 1: a cross cut of a rice root with a strand in the middle and a full ring of cortex cells. Panel 2: some rows of cortex cells are crossed out and shrink. "
            "Panel 3: a ring of air channels with thin spokes between them. Panel 4: a rice plant in water, with dashed arrows for air from the leaves down through the stem and a root "
            "to its tip; the upper part of the root has a thick outer line and the last part near the tip has small arrows out into the mud.")
def channels(c):
    c.view(0, W, 0, H)
    for k, (name, words) in enumerate((("full", "living cells"), ("cells die", "in rows"), ("channels", "thin spokes stay"), ("air goes down", "to the tip"))):
        x0 = 0.02 + k * (BW + GAP)
        if k < 3:
            cut(c, x0 + BW / 2, k)
        else:
            plant(c, x0)
        c.rounded_rect(x0, LOW, x0 + BW, TOP + 0.02, 0.05, color="muted", width=0.8)
        head(c, x0 + BW / 2, H - 0.14, f"{k + 1}~~{name}")
        say(c, x0 + BW / 2, 0.16, words)
