"""P1, Chapter 3, fig:p1-03-summary (summary.md). Three systems, two pipes and four walls on one page. No scale."""

import numpy as np

from _p1_03 import (GROUND, GROUND_LINE, HARD, PHLOEM_LINE, SKIN_LINE, WATER, XYLEM_LINE, around, box, bundle, grid, grow, lead, nucleus, oval, say, sieve, soft, stone, tissue, voronoi, w)
from bhb.figlib import figure, tint

W, H = w(1), 2.95


@figure("p1-03-summary", size=(W, H), aspect="equal",
        alt="Three panels. Panel a, three systems: a round stem face with skin, ground tissue and a ring of bundles, each with its name. Panel b, two pipes: an empty "
            "open vessel with a thin arrow up and a sieve tube with plates, a companion cell and a thick arrow down. Panel c, four walls: thin, thick at the corners, "
            "thick all round, and nearly all wall.")
def summary(c):
    c.view(0, W, 0, H)
    # (a) the three systems
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    x, y, r = 0.88, 1.95, 0.70
    q = oval(x, y, r)
    spots = [(around(x, y, 0.49, 45 * k + 22.5), 45 * k + 22.5) for k in range(8)]
    c.polygon(q, fill=GROUND, color=None)
    tissue(c, q, 0.115, "summary", color=tint("plastid", 0.62), width=0.4, k=0.3, holes=[oval(*p, 0.13) for p, _ in spots], edge=0.05, reach=1.25, clip=q)
    c.polygon(q, color=SKIN_LINE, width=2.4)
    for p, a in spots:
        bundle(c, *p, 0.24, angle=a)
    say(c, 0.10, 0.92, "skin", pos="right")
    lead(c, (0.26, 1.02), around(x, y, r, 228))
    say(c, x, 0.62, "ground tissue")
    lead(c, (x, 0.72), (x, y - 0.17))
    say(c, 1.66, 0.92, "bundle", pos="left")
    lead(c, (1.36, 1.02), around(x, y, 0.55, 296))
    # (b) the two pipes
    say(c, 1.86, H - 0.12, "(b)", pos="right")
    lo, hi = 1.12, 2.68
    x = 2.22
    c.polygon(box(x - 0.17, lo, x + 0.17, hi), fill=WATER, color=None)
    for m in (-1, 1):
        c.segment((x + m * 0.17, lo), (x + m * 0.17, hi), color=XYLEM_LINE, width=2.2)
    for u in np.linspace(lo + 0.09, hi - 0.09, 11):
        c.segment((x - 0.17, u), (x + 0.17, u), color=XYLEM_LINE, width=1.5)
    c.arrow((x, lo - 0.04), (x, hi + 0.12), color="ink", width=1.2)
    x = 2.98
    sieve(c, x, lo, hi, (lo + 0.36, lo + 1.20), 0.17, width=1.1, tilt=0.05)
    c.rounded_rect(x + 0.20, lo + 0.42, x + 0.36, lo + 1.22, 0.04, fill="white", color=PHLOEM_LINE, width=1.0)
    nucleus(c, x + 0.28, lo + 0.84, 0.05, 0.08)
    c.arrow((x, hi + 0.06), (x, lo - 0.08), color="ink", width=3.2)
    say(c, 2.22, 0.88, "water")
    say(c, 2.22, 0.70, "dead")
    say(c, 3.02, 0.88, "sugar")
    say(c, 3.02, 0.70, "alive")
    # (c) the four walls
    say(c, 3.60, H - 0.12, "(c)", pos="right")
    s = 0.62
    for k, words in enumerate(("thin", "thick corners", "thick all round", "nearly all wall")):
        x0, y0 = 3.56, 2.12 - 0.68 * k
        sq = box(x0, y0, x0 + s, y0 + s * 0.94)
        big = box(x0 - 0.3, y0 - 0.3, x0 + s + 0.3, y0 + s + 0.3)
        if k == 0:
            c.shapes([soft(q, 0.36, 3) for q in voronoi(grid(big, 0.27, "s0", jitter=0.1), 0.01)], fill=GROUND, color=GROUND_LINE, width=0.8, layer=2, clip=sq)
        elif k == 1:
            c.polygon(sq, fill=tint("wall", 0.45), color=None)
            c.shapes([soft(q, 0.42, 3) for q in voronoi(grid(big, 0.17, "s1", jitter=0.1), 0.018)], fill="white", color=GROUND_LINE, width=0.5, layer=2, clip=sq)
        elif k == 2:
            qs = voronoi(grid(big, 0.16, "s2", jitter=0.1), 0.0)
            c.shapes(qs, fill=HARD, color="ink", width=0.6, layer=2, spline=False, clip=sq)
            c.shapes([soft(grow(q, 0.34), 0.3, 3) for q in qs], fill="white", color="ink", width=0.4, layer=2, clip=sq)
        else:
            stone(c, x0 + s / 2, y0 + s * 0.47, 0.27, "s3")
        c.polygon(sq, color="ink", width=0.8)
        say(c, x0 + s + 0.07, y0 + s * 0.47, words, pos="right")
