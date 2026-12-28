"""F12, Chapter 5, fig:f12-05-water-strip (04-water-up-air-down.md). The four steps of mech:f12-05-water-way, each at its own scale. Blue is water."""

import numpy as np
from _f12_05 import CRUMB, GREEN, LEAF, LEAF2, ROOT, STEM, WATER, WET, crumb, curve, leaf, line, stroke, tint, w

from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4           # one panel for each step of mech:f12-05-water-way

W, H = 2.55, 1.52
SKIN = tint(GREEN, 0.82)


def cells(c, x0, y0, x1, y1):
    """The skin of a leaf from above: a sheet with wavy cell walls."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=SKIN, color=None)
    t = np.linspace(0, 1, 60)
    edge = tint(GREEN, 0.50)
    for k, y in enumerate(np.linspace(y0, y1, 4)[1:-1]):
        c.path(np.stack([x0 + (x1 - x0) * t, y + 0.035 * np.sin(2 * np.pi * (4 * t * (x1 - x0) + 0.3 * k))], axis=1), color=edge, width=0.8)
    for j in range(3):
        a, b = np.linspace(y0, y1, 4)[j:j + 2]
        for k in range(int((x1 - x0) / 0.55) + 1):
            x = x0 + 0.20 + 0.55 * k + (0.26 if j % 2 else 0.0)
            if x < x1 - 0.05:
                c.path(np.stack([x + 0.03 * np.sin(2 * np.pi * 1.5 * t), a + (b - a) * t], axis=1), color=edge, width=0.8)


def pore(c, x, y, s, gap):
    """Two curved cells with a pore of the half height `gap` between them; s is half of their length."""
    t = np.linspace(-1, 1, 41)
    if gap > 0:
        g = gap * np.sqrt(1 - t**2)
        c.polygon(np.vstack([np.stack([x + 0.62 * s * t, y + g], axis=1), np.stack([x + 0.62 * s * t, y - g], axis=1)[::-1]]), fill="#14402B", color=None)
    for m in (1, -1):
        inner = y + m * np.maximum(gap * np.sqrt(np.clip(1 - (t / 0.62) ** 2, 0, 1)), 0.0)
        outer = y + m * (0.40 * s + 0.55 * gap) * (1 - np.abs(t) ** 2.6) ** 0.55
        outer = np.where(m * outer > m * inner, outer, inner)
        c.polygon(np.vstack([np.stack([x + s * t, inner], axis=1), np.stack([x + s * t, outer], axis=1)[::-1]]), fill=LEAF, color="ink", width=1.1)
        for k in (-0.64, -0.32, 0.0, 0.32, 0.64):
            c.circle((x + s * k, y + m * (0.27 * s + 0.5 * gap) * (1 - abs(k) ** 2.6) ** 0.8), 0.030, fill=tint(GREEN, 0.05), color=None, n=16)


@figure("f12-05-water-strip", size=(w(1), 3.5), panels=PANELS, cols=2,
        alt="Four panels. Panel a: a root tip with fine hairs between crumbs of soil that wear blue films of water. Panel b: a stem cut lengthwise, with three pipes and arrows that point up. Panel c: an open pore between two curved cells, with arrows that point out. Panel d: the same pore closed, and a limp leaf.")
def draw(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    # (a) the root tip among the crumbs
    root = curve([(1.28, 1.60), (1.27, 1.0), (1.30, 0.55), (1.28, 0.20)], 81)
    hairs = []
    rs = sh.rng("hairs", 1)
    for k in range(17):
        i = 3 + 3 * k
        for m in (1, -1):
            L = rs.uniform(0.34, 0.50) * min(1.0, (60 - i) / 18)
            p = root[i] + np.array([m * 0.08, 0])
            hairs.append(curve([p, p + np.array([m * L * 0.5, rs.uniform(-0.03, 0.03)]), p + np.array([m * L, rs.uniform(-0.05, 0.05)])], 13))
    rocks = [(0.30, 1.22, 0.26), (0.28, 0.62, 0.24), (0.52, 0.22, 0.17), (0.73, 0.93, 0.13), (0.82, 0.52, 0.15), (0.98, 0.17, 0.12), (0.68, 1.36, 0.10), (0.12, 0.17, 0.10),
             (2.26, 1.20, 0.25), (2.20, 0.58, 0.27), (1.84, 0.92, 0.14), (1.76, 0.42, 0.14), (1.88, 1.34, 0.11), (1.62, 0.13, 0.10), (2.40, 0.16, 0.12), (2.0, 0.17, 0.10)]
    for i, (x, y, r) in enumerate(rocks):
        crumb(a, x, y, r, i, wet=0.035)
    for h in hairs:
        stroke(a, h, color="ink", width=2.0)
        stroke(a, h, color=ROOT, width=1.2)
    u = np.linspace(0, 1, 81)
    a.polygon(sh.tube(root, 0.25 * np.sqrt(np.clip((1.0 - u) / 0.16, 0, 1))), fill=ROOT, color="ink", width=1.0)
    a.caption = "in"
    # (b) the stem with its pipes
    b.polygon([(0.42, 0), (2.12, 0), (2.12, H), (0.42, H)], fill=LEAF, color=None)
    for x in (0.42, 2.12):
        b.path([(x, 0), (x, H)], color="ink", width=1.4)
    for x in (0.79, 1.27, 1.75):
        b.polygon([(x - 0.13, 0), (x + 0.13, 0), (x + 0.13, H), (x - 0.13, H)], fill=WET, color=None)
        for m in (1, -1):
            b.path([(x + m * 0.13, 0), (x + m * 0.13, H)], color="ink", width=0.9)
        for y in np.arange(0.06, H, 0.12):
            b.path([(x - 0.13, y), (x + 0.13, y + 0.03)], color=tint(WATER, 0.05), width=0.6)
        b.path([(x, 0.34), (x, 1.24)], color="white", width=4.4, arrow="->")
        b.path([(x, 0.34), (x, 1.22)], color="ink", width=2.0, arrow="->")
    b.caption = "up"
    # (c) the open pore
    cells(d, 0.1, 0.05, W - 0.1, 0.98)
    pore(d, W / 2, 0.42, 0.62, 0.15)
    for x0, x1, y1 in ((-0.20, -0.42, 1.36), (0.0, 0.0, 1.46), (0.20, 0.42, 1.36)):
        d.spline([(W / 2 + x0, 0.42), (W / 2 + x0 * 1.3, 0.90), (W / 2 + x1, y1)], color=WATER, width=2.4, arrow="->")
    d.caption = "out"
    # (d) the closed pore and the limp leaf
    cells(e, 0.1, 0.05, 1.42, 0.98)
    pore(e, 0.76, 0.50, 0.52, 0.0)
    line(e, (1.72, 0.05), (1.73, 0.8), (1.76, 1.22), color=STEM, width=4.0)
    line(e, (1.75, 1.15), (1.88, 1.35), (2.05, 1.30), (2.12, 1.14), color=STEM, width=2.4)
    leaf(e, (2.12, 1.15), -86, 0.92, fill=LEAF2, form=[(0, 0), (0.12, 0.09), (0.40, 0.15), (0.70, 0.12), (0.90, 0.05), (1.0, 0)], width=0.9, veins=0)
    for y in (0.96, 0.83, 0.70, 0.57):
        for m in (1, -1):
            line(e, (2.133 + 0.055 * (0.95 - y), y), (2.133 + m * 0.07, y - 0.09), color=STEM, width=0.6)
    e.caption = "shut"
