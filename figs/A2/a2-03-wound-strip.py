"""A2, Chapter 3, fig:a2-03-wound-strip (06-how-a-cut-closes.md). A small cut at six moments.

Times: 5 mm cuts on the forearms of 14 volunteers, neutrophils most at day 1, macrophages at day 2, new epidermis closed by day 2 in 5 of 11 and in all by day 4
(ref engelhardt1998); fibroblasts from day 2 to 3, new collagen most in the first weeks, remodelling for a year (ref almadani2021)."""

import numpy as np
from _a2_03 import BLOOD, DERMIS, FIBRE, NUC, head, oval, say, w

from bhb.figlib import figure, tint

PANELS = 6
W, H = w(1), 3.50
PW, PH, GAP = 1.68, 1.10, 0.105
NAMES = [("Day 0", "a clot fills the cut"), ("Day 1", "neutrophils arrive"), ("Day 2", "macrophages clean"), ("Day 4", "the surface is closed"), ("Day 14", "new cords, many cells"), ("One year", "a scar stays")]
EPIF = "#E3C48F"


def panel(c, x0, y0, k):
    rng = np.random.default_rng(11 + k)
    x1, top, mid = x0 + PW, y0 + PH - 0.16, x0 + PW / 2
    under, deep = top - 0.17, y0 + 0.17
    half = [0.26, 0.26, 0.25, 0.22, 0.16, 0.10][k]
    c.polygon([(x0, y0), (x1, y0), (x1, under), (x0, under)], fill=DERMIS, color=None)
    gap = lambda y, m=0.0: half * (0.35 + 0.65 * np.clip((y - deep) / (top - deep), 0, 1)) + m
    # cords of the whole skin, cut off at the wound
    for _ in range(46):
        x, y, t = rng.uniform(x0 + 0.02, x1 - 0.02), rng.uniform(y0 + 0.04, under - 0.05), rng.uniform(-0.7, 0.7)
        s = np.linspace(-0.15, 0.15, 7)
        p = np.stack([x + s * np.cos(t), y + s * np.sin(t) + 0.018 * np.sin(40 * s)], axis=1)
        ok = (p[:, 0] > x0 + 0.01) & (p[:, 0] < x1 - 0.01) & (p[:, 1] > y0 + 0.01) & (p[:, 1] < under - 0.02) & ((np.abs(p[:, 0] - mid) > gap(p[:, 1], 0.03)) | (p[:, 1] < deep - 0.02))
        if ok.all():
            c.spline(p, color=FIBRE, width=0.9)
    # what lies in the cut
    ys = np.linspace(deep, under if k > 1 else top - 0.02, 12)
    fill = [tint("energy", 0.42), tint("energy", 0.50), tint("energy", 0.68), tint("energy", 0.80), tint("signal", 0.80), tint("signal", 0.84)][k]
    bed = np.vstack([np.stack([mid - gap(ys), ys], axis=1), np.stack([mid + gap(ys), ys], axis=1)[::-1]])
    c.polygon(bed, fill=fill, color=None)
    # epidermis from both sides
    reach = [half, half * 0.55, 0.03, 0.0, 0.0, 0.0][k]
    for m in (-1, 1):
        side = x0 if m < 0 else x1
        e = mid + m * reach
        full = mid + m * (half + 0.03)
        if k in (1, 2):
            p = [(side, top), (full, top), (mid + m * gap(top - 0.10), top - 0.10), (e, under - 0.01), (e, under - 0.055), (full, under - 0.03), (side, under)]
        else:
            p = [(side, top), (e, top), (e, under), (side, under)]
        c.polygon(p, fill=EPIF, color=None)
        q = p[1:-1] if k in (1, 2) else ([p[1], p[2]] if k == 0 else [])
        c.path([(side, top), *q, (side, under)] if k < 3 else [(side, under), (mid, under)], color="membrane", width=0.9)
        if k >= 3:
            c.path([(side, top), (mid, top)], color="membrane", width=0.9)
    # scab
    if k == 0:
        v = gap(top)
        c.polygon([(mid - v, top - 0.03), (mid - v, top), (mid - v * 0.4, top + 0.045), (mid + v * 0.5, top + 0.04), (mid + v, top), (mid + v, top - 0.03)], fill=fill, color=None)
    if k in (1, 2):
        v = gap(top) + 0.05
        lo = top - 0.03 if k < 2 else under + 0.03
        c.polygon([(mid - v, top + 0.01), (mid - v * 0.4, top + 0.055), (mid + v * 0.5, top + 0.045), (mid + v, top + 0.01), (mid + v * 0.7, lo), (mid - v * 0.7, lo)], fill="#5E1B16", color="#3A100D", width=0.6)
    # vessels
    for m in (-1, 1):
        c.spline([(mid + m * 0.62, y0), (mid + m * 0.60, y0 + 0.30), (mid + m * 0.66, under - 0.08), (mid + m * 0.52, under - 0.10), (mid + m * 0.50, y0 + 0.25), (mid + m * 0.53, y0)], color=BLOOD, width=1.6)
        if k == 3:
            c.spline([(mid + m * 0.50, y0 + 0.30), (mid + m * 0.22, y0 + 0.42), (mid + m * 0.06, y0 + 0.62), (mid + m * 0.16, y0 + 0.66), (mid + m * 0.30, y0 + 0.50), (mid + m * 0.50, y0 + 0.44)], color=BLOOD, width=1.2)
    # cells in the bed
    def spots(n, a):
        out = []
        for _ in range(4000):
            if len(out) == n:
                break
            y = rng.uniform(deep + 0.05, (under if k > 1 else top) - 0.12)
            x = mid + rng.uniform(-1, 1) * max(gap(y) + (0.12 if k in (1, 2) else -0.05), 0.03)
            if all(np.hypot(x - u, y - v) > a for u, v in out):
                out.append((x, y))
        return out
    if k == 0:
        for x, y in spots(16, 0.055):
            c.polygon(oval(x, y, 0.028, 0.022), fill=BLOOD, color=None)
    elif k == 1:
        for x, y in spots(15, 0.09):
            c.polygon(oval(x, y, 0.04), fill="white", color="dna", width=0.6)
            for d in (-0.015, 0.003, 0.016):
                c.polygon(oval(x + d, y + (0.010 if d < 0.003 and d > -0.01 else -0.006), 0.010), fill="dna", color=None)
    elif k == 2:
        for x, y in spots(9, 0.12):
            c.polygon(oval(x, y, 0.062, 0.050), fill="white", color="dna", width=0.7)
            c.polygon(oval(x + 0.012, y, 0.024, 0.020), fill=NUC, color="dna", width=0.4)
    elif k in (3, 4):
        for x, y in spots(8 if k == 3 else 11, 0.075):
            t = rng.uniform(-0.3, 0.3)
            p = np.array([(-0.075, 0), (0, 0.022), (0.075, 0), (0, -0.022)]) @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]) + [x, y]
            c.polygon(p, fill="white", color="ink", width=0.6)
            c.polygon(oval(x, y, 0.018, 0.011), fill=NUC, color=None)
    if k >= 4:
        for y in np.linspace(deep + 0.03, under - 0.05, 8 if k == 4 else 14):
            v = gap(y) + 0.06
            c.spline([(mid - v, y), (mid - v / 3, y + 0.008), (mid + v / 3, y - 0.008), (mid + v, y)], color=tint("signal", 0.45) if k == 4 else tint("signal", 0.15), width=0.8 if k == 4 else 1.1)
    c.path([(x0, top), (x0, y0), (x1, y0), (x1, top)], color="ink", width=0.8)


@figure("a2-03-wound-strip", size=(W, H), aspect="equal",
        alt="Six drawings of the same small cut, from the side. Day 0: a red clot fills the gap. Day 1: a scab lies on top and small round cells with lobed nuclei gather below. Day 2: larger round cells lie in the gap and the epidermis creeps "
            "in from both sides below the scab. Day 4: the epidermis is closed, and long cells and new vessels fill the gap. Day 14: thin level cords lie among long cells. One year: a narrow scar of thick level cords, with few cells.")
def strip(c):
    c.view(0, W, 0, H)
    for k, (day, words) in enumerate(NAMES[:PANELS]):
        x0 = 0.02 + (k % 3) * (PW + GAP)
        y0 = H - 1.38 - (k // 3) * 1.76
        head(c, x0 + PW / 2, y0 + PH + 0.12, day)
        panel(c, x0, y0, k)
        say(c, x0 + PW / 2, y0 - 0.14, words)
