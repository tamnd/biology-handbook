"""P1, Chapter 12, fig:p1-12-bean-inside (section 5). A bean flower cut open, the pollen grain and the embryo sac."""

import math

import numpy as np

from _p1_12 import DIP, DIPS, HAP, HAPD, HAPS, curve, embryo_sac, lead, line, oval, pollen, say, sets, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5


@figure("p1-12-bean-inside", size=(W, H), aspect="equal",
        alt="Panel a: a bean flower cut open, marked 2n, with ten stamens round a small pod that holds a row of ovules. Panel b: a pollen grain in a lens, marked "
            "n, with a large cell and a small cell inside it, and beside it the state in the tube with two sperm cells. Panel c: an ovule in a lens, its coats and "
            "stalk marked 2n, and in its middle the embryo sac marked n with seven cells: an egg with two companions at the opening, three cells at the far end, "
            "and a large cell with two nuclei.")
def inside(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.10, "(a)", pos="right")
    # the petals behind
    c.polygon(sh.spline([(0.52, 1.02), (0.36, 1.62), (0.18, 2.35), (0.50, 3.00), (1.05, 3.12), (1.42, 2.72), (1.36, 2.10), (1.10, 1.52), (0.92, 1.02)], 10, closed=True), fill="white", color="ink", width=1.0)
    c.polygon(sh.spline([(0.74, 1.00), (1.02, 1.42), (1.50, 1.72), (2.02, 1.62), (2.12, 1.24), (1.74, 0.94), (1.20, 0.88)], 10, closed=True), fill="white", color="ink", width=1.0)
    # the stalk of the flower and the green cup
    line(c, (0.20, 0.30), (0.40, 0.62), (0.66, 0.92), width=5.0)
    line(c, (0.20, 0.30), (0.40, 0.62), (0.66, 0.92), width=3.6, color=DIP)
    c.polygon(sh.spline([(0.56, 0.80), (0.44, 1.04), (0.50, 1.22), (0.68, 1.12), (0.86, 1.10), (1.00, 0.98), (0.84, 0.80), (0.68, 0.76)], 8, closed=True), fill=DIP, color="ink", width=0.9)
    # the young pod, cut open, and its style
    mid = curve([(0.70, 0.98), (0.98, 1.36), (1.14, 1.80), (1.14, 2.22)], 80)
    v = 0.235 * np.sin(np.linspace(0.30, math.pi * 0.96, 80)) ** 0.7
    c.polygon(sh.tube(mid, v), fill=DIPS, color="ink", width=1.1)
    line(c, mid[-1], (1.12, 2.42), (1.02, 2.60), width=2.6)
    line(c, mid[-1], (1.12, 2.42), (1.02, 2.60), width=1.4, color=DIP)
    c.circle((1.01, 2.62), 0.045, fill=DIP, color="ink", width=0.8)
    nr = sh.normals(mid)
    for i in (18, 30, 42, 54, 66):
        p = mid[i] + nr[i] * 0.012
        c.path([mid[i] - nr[i] * v[i] / 2 * 0.9, p], color="ink", width=0.8)
        c.polygon(oval(*p, 0.062, 0.045, 60), fill=DIP, color="ink", width=0.7)
        c.polygon(oval(*p, 0.026, 0.016, 60), fill=HAPD, color=None)
    # ten stamens, five on each side of the pod
    ends = [(0.50, 2.06), (0.60, 2.30), (0.70, 2.50), (0.40, 1.80), (0.82, 2.66), (1.62, 2.02), (1.56, 2.28), (1.46, 2.48), (1.64, 1.76), (1.32, 2.64)]
    for k, (x, y) in enumerate(ends):
        side = -1 if k < 5 else 1
        foot = (0.68 + side * 0.03, 1.00)
        m = 0.46 if k < 5 else 0.54
        via = (foot[0] * (1 - m) + x * m + side * 0.05 - (0.05 if k < 5 else -0.03), foot[1] * (1 - m) + y * m - (0.0 if k < 5 else 0.12))
        line(c, foot, via, (x, y), width=0.9)
        a = math.degrees(math.atan2(y - via[1], x - via[0]))
        c.polygon(oval(x, y, 0.072, 0.040, a), fill="white", color="ink", width=0.8)
        c.path([(x - 0.06 * math.cos(math.radians(a)), y - 0.06 * math.sin(math.radians(a))), (x + 0.06 * math.cos(math.radians(a)), y + 0.06 * math.sin(math.radians(a)))], color="series3", width=1.3)
    sets(c, 0.62, 0.44, two=True)
    # (b) the pollen grain in a lens
    say(c, 2.50, H - 0.10, "(b)", pos="right")
    lead(c, (1.66, 2.08), (2.60, 2.62))
    c.circle((3.00, 2.72), 0.46, fill="white", color="ink", width=1.1)
    pollen(c, 3.00, 2.72, 0.32)
    sets(c, 3.62, 2.98)
    c.arrow((3.54, 2.72), (3.82, 2.72), color="ink", width=1.2)
    t = curve([(4.16, 2.68), (4.52, 2.72), (4.84, 2.60), (5.14, 2.62)], 60)
    c.circle((4.12, 2.70), 0.19, fill=HAP, color="ink", width=1.4)
    c.polygon(sh.tube(t, 0.15), fill=HAPS, color="ink", width=0.9)
    for u in (30, 41):
        c.polygon(oval(*t[u], 0.072, 0.040, -12), fill=HAPD, color="ink", width=0.5)
    c.circle(t[52], 0.032, fill="white", color="series3", width=1.0)
    lead(c, t[36] + np.array([0, 0.05]), (4.64, 2.96))
    say(c, 4.62, 3.06, "two sperm cells")
    say(c, 4.60, 2.30, "in the tube")
    # (c) the ovule in a lens
    say(c, 2.50, 1.92, "(c)", pos="right")
    x, y, r = 3.18, 0.96, 0.80
    lead(c, (1.20, 1.52), (2.42, 1.18))
    c.circle((x, y), r, fill="white", color="ink", width=1.1)
    ov = np.array([x, y + 0.02])
    line(c, (x - 0.66, y + 0.42), (x - 0.50, y + 0.30), (x - 0.38, y + 0.10), width=9.0)
    line(c, (x - 0.66, y + 0.42), (x - 0.50, y + 0.30), (x - 0.38, y + 0.10), width=7.4, color=DIP)
    for a, b, f in ((0.62, 0.50, DIP), (0.52, 0.41, DIPS)):
        o = oval(*ov, a, b)
        g = np.array([p for p in o if not (p[0] > ov[0] + 0.7 * a and abs(p[1] - ov[1]) < 0.035)])
        c.polygon(g, fill=f, color="ink", width=0.9)
    c.polygon([(x + 0.40, y + 0.055), (x + 0.68, y + 0.045), (x + 0.68, y - 0.005), (x + 0.40, y - 0.015)], fill="white", color=None)
    embryo_sac(c, x - 0.02, y + 0.02, 0.86)
    sets(c, x + 0.02, y + 0.35, two=True)
    sets(c, x - 0.05, y - 0.14)
    lead(c, (x + 0.22, y + 0.0), (4.12, 0.62))
    say(c, 4.14, 0.60, "egg", pos="right")
    lead(c, (x - 0.06, y + 0.055), (4.12, 1.46))
    say(c, 4.14, 1.56, "two nuclei,", pos="right")
    say(c, 4.14, 1.38, "one large cell", pos="right")
    lead(c, (x + 0.66, y + 0.02), (4.12, 1.02))
    say(c, 4.14, 1.02, "opening", pos="right")
