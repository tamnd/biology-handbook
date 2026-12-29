"""M1, Chapter 7, fig:m1-07-silk-sheet (section 7). Stacked sheets after the model of Marsh, Corey and Pauling, and crystals in a thread. Not to scale."""

import numpy as np

from _m1_07 import ball, curve, inch, say, sh, tint, w
from bhb.figlib import figure

W, H = w(1), 2.85


@figure("m1-07-silk-sheet", size=(W, H), aspect="equal",
        alt="Panel a: four sheets seen from the edge, each a zigzag line. Small dots marked G stand on one side of each sheet and larger balls marked A on the other. G faces "
            "G at a small distance and A faces A at a larger distance. Panel b: a piece of thread, with small blocks of parallel lines that lie along the thread and "
            "loose wavy chains that run from block to block. Arrows at both ends show the pull.")
def silk_sheet(c):
    inch(c, W, H)
    say(c, 0.02, 2.74, "(a)", pos="right")
    say(c, 2.62, 2.74, "(b)", pos="right")
    # (a) four sheets; up is the side of the alanines
    x0, step, amp = 0.22, 0.155, 0.055
    level = [(0.42, -1), (0.98, 1), (1.36, -1), (1.92, 1)]
    level = [(y + 0.12, side) for y, side in level]
    for y, side in level:                           # side: where the alanines stand
        side = -side
        pts = [(x0 + step * k, y + amp * (1 if k % 2 else -1)) for k in range(12)]
        c.path(pts, color="protein", width=2.0)
        for k in range(12):
            up = 1 if k % 2 else -1
            x, yy = pts[k]
            if up == side:
                c.path([(x, yy), (x, yy + 0.07 * up)], color="ink", width=1.0)
                ball(c, x, yy + 0.10 * up, 0.062, "accent", "white", 0.6)
            else:
                ball(c, x, yy + 0.035 * up, 0.022, "ink", None)
    x = x0 + 11 * step + 0.10
    a_mid, g_mid = (level[0][0] + level[1][0]) / 2, (level[1][0] + level[2][0]) / 2
    say(c, x, a_mid, "A to A", pos="right", color="accent")
    say(c, x, g_mid, "G to G", pos="right")
    say(c, x, (level[2][0] + level[3][0]) / 2, "A to A", pos="right", color="accent")
    say(c, 1.10, 0.16, "sheets, seen from the edge")
    # (b) the thread
    lo, hi, yb, yt = 3.02, 4.92, 0.50, 2.26
    c.path([(lo, yb), (hi, yb), (hi, yt), (lo, yt)], closed=True, fill=tint("protein", 0.90), color=None)
    for y in (yb, yt):
        c.path([(lo, y), (hi, y)], color="protein", width=1.2)
    blocks = [(3.42, 2.02), (4.42, 1.94), (3.92, 1.60), (3.38, 1.20), (4.52, 1.26), (3.94, 0.78), (4.62, 0.70)]
    half, gap = 0.17, 0.045
    ends = {(i, m, k): np.array([x + m * half, y + gap * k]) for i, (x, y) in enumerate(blocks) for m in (-1, 1) for k in range(-2, 3)}
    rs = sh.rng("m1-07-silk")
    links = [((0, 1, 1), (1, -1, 1)), ((0, 1, -1), (2, -1, 1)), ((2, 1, 1), (1, -1, -1)), ((0, -1, -2), (3, -1, 2)), ((3, 1, 1), (2, -1, -1)), ((2, 1, -1), (4, -1, 1)),
             ((3, 1, -1), (5, -1, 1)), ((5, 1, 1), (4, -1, -1)), ((5, 1, -1), (6, -1, 0)), ((1, 1, -2), (4, 1, 2)), ((4, 1, -2), (6, 1, 2))]
    for p, q in links:
        a, b = ends[p], ends[q]
        out = 0.10
        pts = [a, a + (out * p[1], 0)]
        n = 5
        across = np.array([-(b - a)[1], (b - a)[0]]) / max(np.linalg.norm(b - a), 1e-6)
        for j in range(1, n):
            pts.append((a + (out * p[1], 0)) * (1 - j / n) + (b + (out * q[1], 0)) * j / n + across * 0.045 * (-1) ** j * (0.8 + 0.4 * rs.rand()))
        pts += [b + (out * q[1], 0), b]
        c.path(curve(pts), color="protein", width=1.0)
    for p, x in (((0, -1, 1), lo), ((3, -1, -1), lo), ((5, -1, -1), lo), ((1, 1, 1), hi), ((4, 1, 0), hi), ((6, 1, -1), hi)):
        a = ends[p]
        t = np.linspace(0, 1, 40)
        c.path(np.stack([a[0] + (x - a[0]) * t, a[1] + 0.035 * np.sin(4 * np.pi * t)], axis=1), color="protein", width=1.0)
    for x, y in blocks:
        for k in range(-2, 3):
            c.path([(x - half, y + gap * k), (x + half, y + gap * k)], color="accent", width=2.0)
    mid = (yb + yt) / 2
    c.arrow((lo - 0.06, mid), (lo - 0.38, mid), color="ink", width=2.0)
    c.arrow((hi + 0.04, mid), (hi + 0.34, mid), color="ink", width=2.0)
    say(c, (lo + hi) / 2, 2.44, "crystals and loose chains")
    say(c, (lo + hi) / 2, 0.16, "a piece of thread, pulled")
