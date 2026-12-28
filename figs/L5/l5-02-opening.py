"""L5, Chapter 2, fig:l5-02-opening (index.md). A window onto a street corner, with an open notebook on the sill. Our own
drawing; no real place."""

import numpy as np

from _l5_02 import BLUE, BROWN, CODE, GREEN, PAPER, RED, TILE, pencil, pigeon, scrawl, sparrow, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5


@figure("l5-02-opening", size=(W, H), aspect="equal",
        alt="A drawing of a view through an open window onto a street corner. Four small brown birds sit on a wire. Three"
            " pigeons stand on the ridge of a tiled roof. A tree stands at the corner. On the window sill lie an open notebook"
            " with a page of writing, a pencil and a watch.")
def opening(c):
    c.view(0, W, 0, H)
    x0, x1, y0, y1 = 0.45, W - 0.45, 0.98, H - 0.14
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(BLUE, 0.88), color=None)
    # the house on the left, with a tiled roof
    c.polygon([(x0, y0), (2.25, y0), (2.25, 2.0), (x0, 2.0)], fill=tint(BROWN, 0.82), color="ink", width=0.8)
    c.polygon([(x0, 2.0), (2.42, 2.0), (2.05, 2.5), (x0, 2.5)], fill=tint(TILE, 0.5), color="ink", width=0.8)
    for k in range(1, 3):
        c.segment((x0, 2.0 + 0.167 * k), (2.42 - 0.123 * k, 2.0 + 0.167 * k), color="muted", width=0.5)
    c.polygon([(1.42, y0), (1.86, y0), (1.86, 1.72), (1.42, 1.72)], fill=tint(BROWN, 0.3), color="ink", width=0.8)
    c.polygon([(0.72, 1.35), (1.16, 1.35), (1.16, 1.76), (0.72, 1.76)], fill=tint(BLUE, 0.6), color="ink", width=0.8)
    c.segment((0.94, 1.35), (0.94, 1.76), color="ink", width=0.6)
    # the side street with a low wall and the tree
    c.polygon([(2.25, y0), (x1, y0), (x1, 1.28), (2.25, 1.28)], fill=tint("ink", 0.82), color="ink", width=0.6)
    c.polygon([(3.05, 1.28), (x1, 1.28), (x1, 1.6), (3.05, 1.6)], fill=tint(BROWN, 0.68), color="ink", width=0.8)
    for k in range(1, 6):
        c.segment((3.05 + 0.32 * k, 1.28), (3.05 + 0.32 * k, 1.6), color="muted", width=0.5)
    c.polygon([(4.05, 1.28), (4.2, 1.28), (4.17, 2.05), (4.07, 2.05)], fill=tint(BROWN, 0.2), color="ink", width=0.8)
    for a, b, r in ((3.86, 2.12, 0.27), (4.36, 2.1, 0.26), (4.12, 2.36, 0.33)):
        t = np.linspace(0, 2 * np.pi, 48, endpoint=False)
        q = r * (1 + 0.05 * np.cos(8 * t))
        c.spline(np.stack([a + q * np.cos(t), b + q * np.sin(t)], axis=1), closed=True, fill=tint(GREEN, 0.45), color="ink", width=0.7)
    # the post and the wire
    c.polygon([(2.72, 1.28), (2.8, 1.28), (2.79, 3.1), (2.73, 3.1)], fill=tint("ink", 0.4), color="ink", width=0.7)
    t = np.linspace(0, 1, 30)
    for d in (0.0, 0.14):
        c.path(np.stack([x0 + (x1 - x0) * t, 3.12 - d - 0.16 * np.sin(np.pi * t)], axis=1), color="ink", width=0.8)
    for u, m in ((0.3, False), (0.38, False), (0.68, True), (0.79, True)):
        sparrow(c, x0 + (x1 - x0) * u, 3.12 - 0.14 - 0.16 * np.sin(np.pi * u), 0.3, mirror=m)
    for a, m in ((0.82, False), (1.24, True), (1.86, False)):
        pigeon(c, a, 2.5, 0.38, mirror=m)
    # the frame and the sill
    for q in ([(0.3, y0), (x0, y0), (x0, y1), (0.3, y1)], [(x1, y0), (x1 + 0.15, y0), (x1 + 0.15, y1), (x1, y1)],
              [(0.3, y1), (x1 + 0.15, y1), (x1 + 0.15, H - 0.02), (0.3, H - 0.02)]):
        c.polygon(q, fill=tint(BROWN, 0.45), color="ink", width=0.9)
    c.polygon([(0.1, 0.04), (W - 0.1, 0.04), (W - 0.3, y0), (0.3, y0)], fill=tint(BROWN, 0.6), color="ink", width=0.9)
    # the notebook, the pencil and the watch
    c.polygon([(1.5, 0.2), (2.55, 0.16), (3.62, 0.2), (3.42, 0.88), (2.55, 0.84), (1.7, 0.88)], fill=PAPER, color="ink", width=1.0)
    c.segment((2.55, 0.16), (2.55, 0.84), color="ink", width=0.8)
    scrawl(c, 1.84, 2.45, 0.76, 6, step=0.085)
    scrawl(c, 2.66, 3.3, 0.76, 3, step=0.085)
    c.segment((3.08, 0.55), (3.1, 0.25), color=RED, width=0.9)
    pencil(c, 4.1, 0.46, 0.85, 24)
    c.path([(0.85, 0.72), (0.85, 0.22)], color=tint("ink", 0.3), width=6)
    c.circle((0.85, 0.47), 0.15, color="ink", fill="white", width=1.0, n=40)
    c.segment((0.85, 0.47), (0.85, 0.36), color="ink", width=0.8)
    c.segment((0.85, 0.47), (0.83, 0.4), color="ink", width=0.8)
