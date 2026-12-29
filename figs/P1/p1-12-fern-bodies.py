"""P1, Chapter 12, fig:p1-12-fern-bodies (section 3). The two green bodies of a fern, each with its own bar."""

import math

import numpy as np

from _p1_12 import BROWN, DIP, DIPS, HAPS, curve, flask, frond, heart, lead, line, oval, pinna, rod, say, sets, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6


def bar(c, x, y, long, words):
    c.segment((x, y), (x + long, y), color="ink", width=1.8)
    for u in (x, x + long):
        c.segment((u, y - 0.03), (u, y + 0.03), color="ink", width=1.0)
    say(c, x + long / 2, y - 0.13, words)


@figure("p1-12-fern-bodies", size=(W, H), aspect="equal",
        alt="Two drawings with scale bars. Panel a: a male fern with several divided leaves that rise from a short stem with roots, marked 2n, with a bar of 20 "
            "centimetres. A round lens beside it shows a lobe of the leaf with two rows of brown dots. Panel b: a flat green heart seen from below, marked n, with "
            "rhizoids at its pointed end, round sacs of sperm between them and flasks near the notch, with a bar of 2 millimetres. Beside it a second heart carries "
            "a young fern with one small leaf and one root, marked 2n.")
def bodies(c):
    c.view(0, W, 0, H)
    # (a) the sporophyte: 80 cm leaves, 20 cm = 0.56 in
    x, y = 1.12, 0.92
    for k, (u, v) in enumerate(((0.10, -0.42), (-0.16, -0.40), (0.30, -0.34), (-0.34, -0.30), (0.02, -0.50), (0.42, -0.20), (-0.46, -0.17))):
        line(c, (x, y - 0.04), (x + 0.5 * u, y + 0.62 * v), (x + u, y + v), width=0.8, color=BROWN)
    for pts, wide in (([(x, y), (x - 0.10, y + 0.75), (x - 0.42, y + 1.55), (x - 0.72, y + 2.02)], 0.62),
                      ([(x, y), (x + 0.10, y + 0.80), (x + 0.30, y + 1.60), (x + 0.52, y + 2.12)], 0.62),
                      ([(x - 0.04, y), (x - 0.34, y + 0.50), (x - 0.72, y + 0.94), (x - 1.00, y + 1.08)], 0.50),
                      ([(x + 0.04, y), (x + 0.36, y + 0.50), (x + 0.72, y + 0.86), (x + 1.02, y + 0.96)], 0.50)):
        frond(c, pts, wide, pairs=15, lobes=7, width=0.4)
    line(c, (x + 0.01, y), (x + 0.03, y + 0.24), (x + 0.07, y + 0.42), width=1.6)          # a young rolled leaf
    t = np.linspace(0, 3.4 * math.pi, 60)
    c.path(np.stack([x + 0.12 - 0.055 * (1 - t / 12.5) * np.cos(t), y + 0.42 + 0.055 * (1 - t / 12.5) * np.sin(t)], 1), color="ink", width=1.4)
    c.polygon(oval(x, y - 0.02, 0.11, 0.10), fill=BROWN, color="ink", width=0.9)
    say(c, 0.02, H - 0.10, "(a)", pos="right")
    sets(c, x - 0.72, y + 0.30, two=True)
    bar(c, 0.10, 0.36, 0.56, "20 cm")
    # the lens with one lobe from below
    lx, ly, r = 2.24, 2.90, 0.40
    c.circle((lx, ly), r, fill="white", color="ink", width=1.1)
    half = sh.spline([(-0.32, 0.13), (-0.10, 0.17), (0.12, 0.155), (0.26, 0.09), (0.32, 0.0)], 6)
    c.polygon(sh.place(np.vstack([half, (half * [1, -1])[::-1]]), (lx, ly), 68), fill=DIP, color="ink", width=0.9)
    c.path(sh.place([(-0.32, 0), (0.26, 0)], (lx, ly), 68), color="ink", width=0.7)
    for u in (-0.23, -0.11, 0.01, 0.13):
        for m in (1, -1):
            c.circle(sh.place([(u, m * 0.075)], (lx, ly), 68)[0], 0.042, fill="series2", color="ink", width=0.5)
    lead(c, (lx - 0.35, ly - 0.20), (x + 0.44, y + 1.66))
    # (b) the gametophyte from below: 7 mm wide
    say(c, 2.92, H - 0.10, "(b)", pos="right")
    hx, hy, s = 3.62, 2.42, 1.34
    q = heart(c, hx, hy, s)
    c.polygon(q(sh.spline([(0, 0.20), (0.10, 0.10), (0.08, -0.12), (0, -0.24), (-0.08, -0.12), (-0.10, 0.10)], 8, closed=True)), fill=HAPS, color=None)
    for u, v in ((-0.055, 0.11), (0.05, 0.12), (-0.02, 0.04), (0.055, 0.03)):
        flask(c, *q([(u, v)])[0], 0.15, 262, egg=False)
    for u, v in ((-0.10, -0.12), (0.09, -0.11), (0.0, -0.17), (-0.05, -0.26), (0.07, -0.25), (0.17, -0.19), (-0.17, -0.20), (0.01, -0.34)):
        c.circle(q([(u, v)])[0], 0.042, fill="white", color="ink", width=0.7)
        c.stipple(np.array(q([(u, v)])[0]) + np.array([(0, 0.012), (0.014, -0.008), (-0.014, -0.008)]), 0.014, color="series3")
    sets(c, hx - 0.40, hy + 0.18)
    lead(c, q([(0.09, 0.09)])[0], (4.42, 2.66))
    say(c, 4.44, 2.70, "flasks", pos="right")
    lead(c, q([(0.19, -0.19)])[0] + np.array([0.02, 0]), (4.42, 2.10))
    say(c, 4.44, 2.08, "sperm sacs", pos="right")
    lead(c, (hx + 0.20, 1.70), (4.42, 1.62))
    say(c, 4.44, 1.62, "rhizoids", pos="right")
    bar(c, 2.98, 1.48, 2 * s * 0.98 / 7, "2 mm")
    # the heart with a young fern
    hx, hy, s = 3.70, 0.62, 0.74
    q = heart(c, hx, hy, s)
    rod(c, [q([(0, 0.18)])[0], (hx + 0.10, hy + 0.30), (hx + 0.34, hy + 0.44), (hx + 0.56, hy + 0.52)], 0.035, DIP)
    line(c, q([(0, 0.18)])[0], (hx + 0.18, hy - 0.08), (hx + 0.42, hy - 0.30), (hx + 0.52, hy - 0.50), color="series4", width=1.8)
    for a in (62, 26, -10):
        f = sh.spline([(0, 0), (0.12, 0.05), (0.26, 0.085), (0.33, 0.04), (0.31, 0), (0.33, -0.04), (0.26, -0.085), (0.12, -0.05)], 6, closed=True)
        c.polygon(sh.place(f, (hx + 0.55, hy + 0.515), a), fill=DIP, color="ink", width=0.8)
    c.polygon(oval(*q([(0, 0.18)])[0], 0.06), fill=DIPS, color="ink", width=0.8)
    sets(c, hx - 0.20, hy + 0.08)
    sets(c, hx + 1.10, hy + 0.40, two=True)
    say(c, hx + 0.52, hy + 0.12, "young fern", pos="right")
