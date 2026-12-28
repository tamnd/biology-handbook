"""F12, Chapter 4, fig:f12-04-rice-strip (04-the-way-of-a-mouthful.md). The six steps of mech:f12-04-grain, each at its own size. Yellow is starch and sugar."""

import numpy as np
from _f12_04 import BLOOD, BLUE, GOLD, GRAIN, GUT, GUT2, SKIN, STARCH, beads, closed, curve, line, oval, put, rect, scissors, sh, tint, w

from bhb.figlib import figure

PANELS = 6           # one panel for each step of mech:f12-04-grain

W, H = 1.68, 1.32          # one panel, in inches


@figure("f12-04-rice-strip", size=(w(1), 3.35), aspect="equal", panels=PANELS, cols=3,
        alt="Six panels: teeth close on a grain of rice; a stomach half full of soup; strings of beads and open scissors; a finger of the gut wall with short pieces cut beside it; single beads pass through a row of cells; beads in a blood vessel between red cells.")
def draw(c):
    caps = ("teeth", "soup", "the strings are cut", "the last cut", "through the wall", "in the blood")
    for a, cap in zip(c, caps):
        a.view(0, W, 0, H)
        a.caption = cap
    a, b, d, e, f, g = c
    # (a) the teeth
    rect(a, 0, 0, W, H, tint("#C4746A", 0.80))
    for k in range(3):
        x = 0.22 + 0.44 * k
        a.polygon([(x, H), *map(tuple, sh.spline([(x, H - 0.10), (x + 0.02, H - 0.42), (x + 0.10, H - 0.50), (x + 0.20, H - 0.43), (x + 0.30, H - 0.50), (x + 0.38, H - 0.42), (x + 0.40, H - 0.10)], 6)), (x + 0.40, H)], fill="white", color="ink", width=1.0)
        a.polygon([(x, 0), *map(tuple, sh.spline([(x, 0.10), (x + 0.02, 0.34), (x + 0.10, 0.42), (x + 0.20, 0.35), (x + 0.30, 0.42), (x + 0.38, 0.34), (x + 0.40, 0.10)], 6)), (x + 0.40, 0)], fill="white", color="ink", width=1.0)
    for x, y, t, s in ((0.62, 0.62, 8, 0.52), (1.13, 0.60, -14, 0.46)):
        a.polygon(put(x, y, s, t)(closed((-0.5, 0.0), (-0.3, 0.17), (0.2, 0.19), (0.5, 0.02), (0.25, -0.17), (-0.25, -0.18))), fill=GRAIN, color="ink", width=1.0)
    line(a, (1.02, 0.72), (1.08, 0.62), (1.02, 0.56), (1.09, 0.49), width=0.9)
    for x, y in ((0.14, 0.66), (0.32, 0.76), (0.90, 0.80), (1.44, 0.70), (1.56, 0.52), (0.30, 0.50)):
        a.polygon(oval(x, y, 0.045, 0.055, 16), fill=tint(BLUE, 0.40), color=None)
    # (b) the stomach
    q = put(0.76, -1.62, 3.20)
    form = closed((0.0, 0.80), (0.03, 0.72), (0.08, 0.785), (0.16, 0.79), (0.215, 0.68), (0.18, 0.56), (0.08, 0.525), (-0.06, 0.535), (-0.16, 0.53), (-0.17, 0.565), (-0.06, 0.585), (0.02, 0.60), (0.01, 0.68), (-0.035, 0.80))
    b.polygon(q(form), fill=SKIN, color=None)
    p = q(form)
    level = 0.55
    inside = np.array([[x, min(y, level)] for x, y in p])
    b.polygon(inside, fill=tint(GOLD, 0.45), color=None)
    rs = sh.rng("soup", 4)
    for x, y in ((0.70, 0.22), (0.86, 0.36), (1.02, 0.20), (1.14, 0.40), (1.28, 0.30), (0.98, 0.46), (1.22, 0.48), (0.52, 0.17)):
        b.polygon(oval(x, y, rs.uniform(0.03, 0.05), 0.025, 14), fill=GRAIN, color="ink", width=0.5)
    b.path(np.vstack([p, p[:1]]), color="ink", width=2.6)
    b.path(np.vstack([p, p[:1]]), color=GUT2, width=1.2)
    for x0, y0, x1, y1 in ((1.62, 0.52, 1.46, 0.50), (0.92, -0.0, 0.92, 0.04)):
        if y0:
            b.path([(x0, y0), (x1, y1)], color="ink", width=1.6, arrow="->")
    b.path([(0.50, 0.62), (0.68, 0.50)], color="ink", width=1.6, arrow="->")
    # (c) the strings are cut
    r = 0.062
    for y, n, k in ((1.10, 9, 0), (0.24, 9, 2)):
        beads(d, [(0.14 + 0.165 * i, y + 0.045 * np.sin(1.2 * i + k)) for i in range(n)], r)
    beads(d, [(0.14 + 0.165 * i, 0.67) for i in range(5)], r, cut=(3,))
    scissors(d, 1.02, 0.67, 0.56, 180, 24)
    # (d) a finger of the wall with the last scissors
    rect(e, 0, 0, W, 0.16, GUT)
    mid = curve([(0.50, 0.0), (0.50, 0.45), (0.51, 0.80)], 20)
    finger = np.vstack([sh.spline([(0.16, 0.12), (0.27, 0.22), (0.29, 0.70), (0.32, 0.98), (0.50, 1.14), (0.70, 0.98), (0.73, 0.70), (0.75, 0.22), (0.86, 0.12)], 8), [(0.86, 0.0), (0.16, 0.0)]])
    e.polygon(finger, fill=GUT, color=None)
    e.path(np.vstack([[(0.0, 0.16), (0.10, 0.14)], finger[:-2], [(0.95, 0.14), (W, 0.16)]]), color="ink", width=1.1)
    line(e, *mid, color=BLOOD, width=6.0)
    for (x, y), t in (((0.98, 0.86), 180), ((1.02, 0.42), 180)):
        scissors(e, x + 0.12, y, 0.30, 0, 24, k=0.8)
    for x, y in ((1.36, 0.86), (1.38, 0.42)):
        beads(e, [(x, y), (x + 0.15, y)], r)
    for x, y in ((0.88, 0.66), (0.90, 1.08), (1.18, 1.14), (0.86, 0.24), (1.16, 0.62), (1.30, 0.20)):
        e.circle((x, y), r, fill=STARCH, color="ink", width=0.8)
    # (e) the cells of the wall
    for k in range(4):
        x = 0.42 * k
        f.polygon([(x, 0.40), (x + 0.42, 0.40), (x + 0.42, 0.88), (x, 0.88)], fill=GUT, color="ink", width=0.9)
        for j in range(6):
            u = x + 0.05 + 0.064 * j
            line(f, (u, 0.88), (u, 0.955), width=1.6)
        f.polygon(oval(x + 0.21, 0.53, 0.09, 0.065, 20), fill=GUT2, color="ink", width=0.7)
    rect(f, 0, 0.0, W, 0.26, tint("#B03A2E", 0.70), "ink", 0.8)
    for x in (0.21, 1.05):
        f.path([(x, 1.10), (x, 0.70)], color="ink", width=1.3, arrow="->")
        f.path([(x + 0.15, 0.62), (x + 0.15, 0.20)], color="ink", width=1.3, arrow="->")
    for x, y in ((0.10, 1.18), (0.36, 1.12), (0.62, 1.20), (0.84, 1.08), (1.22, 1.16), (1.46, 1.08), (0.50, 0.13), (0.62, 0.74), (0.93, 0.14), (1.47, 0.74), (1.52, 0.12), (0.14, 0.12)):
        f.circle((x, y), 0.055, fill=STARCH, color="ink", width=0.8)
    # (f) the blood
    rect(g, 0, 0.16, W, 1.16, tint("#B03A2E", 0.72))
    for y in (0.10, 1.10):
        rect(g, -0.02, y, W + 0.02, y + 0.12, GUT, "ink", 0.9)
    for x, y, t in ((0.28, 0.84, 20), (0.74, 0.50, -25), (1.22, 0.86, 10), (0.24, 0.42, 60), (1.36, 0.42, -10)):
        z = put(x, y, 0.40, t)
        g.polygon(z(oval(0, 0, 0.5, 0.40)), fill=BLOOD, color="ink", width=0.9)
        g.polygon(z(oval(0, 0, 0.24, 0.18)), fill=tint("#B03A2E", 0.50), color=None)
    for x, y in ((0.52, 0.66), (0.56, 0.98), (0.98, 0.70), (0.98, 0.32), (1.50, 0.66), (0.50, 0.30), (0.90, 0.98), (1.12, 0.58), (1.54, 1.00)):
        g.circle((x, y), 0.055, fill=STARCH, color="ink", width=0.8)
