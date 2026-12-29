"""P1, Chapter 3, fig:p1-03-skin (section 2). The epidermis of a leaf and the cork of a potato, cut across. No scale."""

import numpy as np

from _p1_03 import GREEN, GROUND, GROUND_LINE, MAIN, SKIN, SKIN_LINE, box, grid, lead, nucleus, oval, row, say, soft, voronoi, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
TOP = 1.72
CORK = tint("series2", 0.70)
STARCH = tint("muted", 0.70)


@figure("p1-03-skin", size=(W, H), aspect="equal",
        alt="Two panels side by side. Panel a: the upper edge of a cut leaf. One row of flat brick-like cells covers large green cells. A dark line, the cuticle, "
            "runs over the row. One skin cell grows out into a long pointed hair, and in one place two small curved cells leave a slit between them. Panel b: the "
            "edge of a cut potato. Six rows of flat empty cells lie one on another in neat columns, and below them are large round cells with egg-shaped starch grains.")
def skin(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    say(c, 2.80, H - 0.12, "(b)", pos="right")
    x0, x1, slit = 0.02, 2.48, 1.78
    low = TOP - 0.16
    # the leaf
    c.polygon(box(x0, 0.02, x1, low), fill="white", color=None)
    area = box(x0 - 0.2, -0.315, x1 + 0.2, low - 0.02)
    room = oval(slit, low - 0.06, 0.19, 0.24)
    cells = [soft(q, 0.36, 3) for q in voronoi(grid(area, 0.33, "leaf", holes=[room], edge=0.10), 0.012, 1.25)]
    clip = box(x0, 0.02, x1, low)
    c.shapes(cells, fill=GROUND, color=GROUND_LINE, width=0.9, layer=MAIN, clip=clip)
    rs = sh.rng("p1-03-green")
    dots = []
    for q in cells:
        m = q.mean(axis=0)
        r = m + (sh.resample(q, n=9, closed=True) - m) * 0.76
        dots += [sh.place(sh.blob(0.036, 0.022, 0, n=14), p, rs.uniform(0, 180)) for p in r if x0 + 0.04 < p[0] < x1 - 0.04 and 0.06 < p[1] < low - 0.05]
    c.shapes(dots, fill="plastid", color=None, layer=MAIN)
    bricks = row(c, [(x0, low), (slit - 0.13, low)][::-1], 0.30, 0.16, "left", gap=0.004)
    bricks += row(c, [(slit + 0.13, low), (x1, low)][::-1], 0.30, 0.16, "right", gap=0.004)
    for q in bricks[::2]:
        nucleus(c, q[:, 0].mean() + 0.03, low + 0.075, 0.042, 0.03)
    # the pair of curved cells
    for m in (1, -1):
        g = sh.spline([(slit + m * 0.018, low + 0.02), (slit + m * 0.022, low + 0.10), (slit + m * 0.045, low + 0.19), (slit + m * 0.12, low + 0.16), (slit + m * 0.128, low + 0.04), (slit + m * 0.07, low - 0.02)], 8, closed=True)
        c.polygon(g, fill=GREEN, color=GROUND_LINE, width=1.0)
    for a, b in ((x0, 0.545), (0.655, slit - 0.13), (slit + 0.13, x1)):
        c.segment((a, TOP + 0.012), (b, TOP + 0.012), color="ink", width=2.4)
    c.polygon(sh.spline([(0.545, TOP), (0.565, TOP + 0.18), (0.60, TOP + 0.62), (0.63, TOP + 0.18), (0.655, TOP)], 8), fill=SKIN, color="ink", width=1.0)
    say(c, 0.70, TOP + 0.42, "hair", pos="right")
    say(c, slit, TOP + 0.34, "slit")
    lead(c, (slit, TOP + 0.23), (slit, low + 0.17))
    say(c, 1.18, TOP + 0.20, "cuticle")
    lead(c, (1.18, TOP + 0.10), (1.18, TOP + 0.02))
    # the potato
    a0, a1 = 2.80, 4.40
    n, high = 9, 0.105
    top = TOP + 0.26
    rs = sh.rng("p1-03-cork")
    for k in range(6):
        y = top - high * (k + 1)
        for j in range(n):
            u = a0 + (a1 - a0) * (j + 0.0) / n
            v = a0 + (a1 - a0) * (j + 1.0) / n
            bow = 0.012 * np.sin(np.linspace(0, np.pi, 5))
            up = np.stack([np.linspace(u + 0.006, v - 0.006, 5), y + high - 0.006 + bow], axis=1)
            dn = np.stack([np.linspace(u + 0.006, v - 0.006, 5), y + 0.006 + bow], axis=1)
            c.polygon(np.vstack([dn, up[::-1]]), fill="white", color="series2", width=1.0)
    low = top - 6 * high
    clip = box(a0, 0.02, a1, low - 0.01)
    cells = [soft(q, 0.34, 3) for q in voronoi(grid(box(a0 - 0.2, -0.453, a1 + 0.2, low), 0.46, "potato", edge=0.15, jitter=0.1), 0.012, 1.3)]
    c.shapes(cells, fill="white", color=GROUND_LINE, width=0.9, layer=MAIN, clip=clip)
    grains = []
    for q in cells:
        room_ = sh.Room(q, 0.008, margin=0.03)
        for s in (0.085, 0.07, 0.06, 0.05, 0.05, 0.04, 0.04):
            t = rs.uniform(0, 180)
            g = room_.fit(lambda p: sh.place(sh.blob(s, s * 0.68, 0, n=20), p, t), rs, margin=0.012)
            if g is not None:
                grains.append(g)
    c.shapes(grains, fill=STARCH, color="ink", width=0.5, layer=MAIN, clip=clip)
    c.brace((a1 + 0.05, top), (a1 + 0.05, low), "", math=False)
    say(c, a1 + 0.17, (top + low) / 2, "cork", pos="right")
    say(c, a1 + 0.17, 0.62, "starch", pos="right")
    lead(c, (a1 + 0.16, 0.62), (4.28, 0.62))
