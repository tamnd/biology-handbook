"""P1, Chapter 7, fig:p1-07-spines-traps (section 6). Leaves with another work: spines of a cactus, tendrils of a pea, a pitcher and a snap trap."""

import math

import numpy as np

from _p1_07 import GREEN, LEAF, SOFT, curve, lead, line, oval, say, turned, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.55
PAD = tint("plastid", 0.48)

def cactus(c):
    for x, y, a, b, g in ((0.0, -0.22, 0.34, 0.46, 0.0), (-0.42, 0.34, 0.24, 0.34, 0.45), (0.36, 0.42, 0.25, 0.33, -0.35)):
        c.polygon(oval(x, y, a, b, angle=g), fill=PAD, color="ink", width=1.0)
        for i in range(-1, 2):
            for j in range(-2, 3):
                u, v = i * 0.19 + (0.095 if j % 2 else 0), j * 0.155
                if (u / (a - 0.04)) ** 2 + (v / (b - 0.05)) ** 2 < 1:
                    q = turned([(u, v)], (x, y), g)[0]
                    c.circle(q, 0.016, fill="ink", color=None)
                    for t in (0.5, 1.4, 2.4):
                        c.segment(q, q + 0.105 * np.array([math.cos(t + g), math.sin(t + g)]), color="ink", width=0.8)

def pea(c):
    line(c, (-0.75, -0.66), (-0.72, 0.0), (-0.66, 0.66), color=GREEN, width=3.0)
    for m in (1, -1):
        p = sh.spline([(0, 0), (0.05, 0.17), (0.24, 0.23), (0.34, 0.08), (0.18, 0.0)], 8, closed=True) * [1, m]
        c.polygon(turned(p, (-0.72, -0.18), 0.15), fill=LEAF, color="ink", width=0.8)
    a = curve([(-0.72, -0.18), (-0.2, 0.00), (0.35, 0.10)], 60)
    c.path(a, color=GREEN, width=1.8)
    for k in (26, 44):
        for m in (1, -1):
            q = a[k]
            p = sh.spline([(0, 0), (0.12, 0.10), (0.30, 0.09), (0.40, 0.0), (0.30, -0.09), (0.12, -0.10)], 8, closed=True)
            c.polygon(turned(p, q, 0.2 + m * 1.15, 0.95), fill=LEAF, color="ink", width=0.8)
            c.path(turned([(0, 0), (0.34, 0)], q, 0.2 + m * 1.15, 0.95), color="ink", width=0.5)
    e = a[-1]
    t = np.linspace(0, 1, 90)
    curl = np.stack([e[0] + 0.42 * t + 0.10 * np.sin(18 * t) * t, e[1] + 0.10 * t + 0.10 * np.cos(18 * t) * t], 1)
    c.path(curl, color=GREEN, width=1.6)
    for m in (1, -1):
        q = a[53]
        c.spline([q, q + (0.14, m * 0.24), q + (0.36, m * 0.36), q + (0.44, m * 0.26), q + (0.36, m * 0.22)], color=GREEN, width=1.4)

def pitcher(c):
    # Blade, then the thin tendril, then the pitcher with its lid.
    p = sh.spline([(-1.10, 0.42), (-0.80, 0.60), (-0.35, 0.52), (-0.10, 0.36), (-0.40, 0.28), (-0.82, 0.27)], 10, closed=True)
    c.polygon(p, fill=LEAF, color="ink", width=0.8)
    c.spline([(-1.08, 0.42), (-0.6, 0.43), (-0.12, 0.36), (0.02, 0.10), (0.05, -0.30), (0.20, -0.62), (0.40, -0.60)], color=GREEN, width=1.6)
    body = sh.spline([(0.38, -0.60), (0.56, -0.60), (0.68, -0.38), (0.66, -0.05), (0.70, 0.26), (0.44, 0.20), (0.34, 0.22), (0.38, -0.05), (0.30, -0.36)], 10, closed=True)
    c.polygon(body, fill=SOFT, color="ink", width=1.0)
    c.polygon(oval(0.52, 0.24, 0.185, 0.050, angle=0.10), fill="ink", color=GREEN, width=2.2)
    c.polygon(oval(0.56, 0.50, 0.24, 0.055, angle=0.14), fill=LEAF, color="ink", width=1.0)
    c.path([(0.70, 0.27), (0.76, 0.40), (0.78, 0.53)], color=GREEN, width=2.0)
    ant(c, 0.52, 0.415)

def ant(c, x, y, s=1.0):
    for dx, r in ((-0.045, 0.024), (0.0, 0.016), (0.040, 0.021)):
        c.circle((x + dx * s, y), r * s, fill="ink", color=None)
    for dx in (-0.018, 0.0, 0.018):
        c.segment((x + dx, y), (x + dx * 2.2, y + 0.045), color="ink", width=0.6)

def snap(c):
    # The flat green stalk, then two lobes with teeth; three hairs on each lobe.
    stalk = sh.spline([(-1.05, -0.10), (-0.80, 0.04), (-0.50, 0.14), (-0.20, 0.10), (-0.12, 0.0), (-0.20, -0.10), (-0.50, -0.14), (-0.80, -0.10)], 10, closed=True)
    c.polygon(turned(stalk, (0, -0.10), 0.0), fill=LEAF, color="ink", width=0.8)
    c.path([(-1.0, -0.13), (-0.10, -0.10)], color="ink", width=0.6)
    for m in (1, -1):
        half = [(0.0, 0.0), (0.02, 0.28), (0.16, 0.46), (0.42, 0.50), (0.68, 0.42), (0.80, 0.20), (0.78, 0.0)]
        p = sh.spline(half, 10) * [1, m]
        q = turned(np.vstack([p]), (-0.05, -0.10), 0.0)
        for k in range(8, 53, 4):
            d = q[k + 1] - q[k - 1]
            o = np.array([-d[1], d[0]]) / np.hypot(*d) * m
            c.segment(q[k], q[k] + o * 0.12, color=GREEN, width=1.5)
        c.polygon(q, fill=tint("accent", 0.72), color="ink", width=1.0)
        for x, y in ((0.26, 0.17), (0.50, 0.17), (0.38, 0.31)):
            b = np.array([-0.05 + x, -0.10 + m * y])
            c.segment(b, b + (0.03, 0.09), color="ink", width=1.0)
            c.circle(b, 0.012, fill="ink", color=None)
    c.segment((-0.05, -0.10), (0.73, -0.10), color="ink", width=1.4)

@figure("p1-07-spines-traps", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: three flat green pads of a prickly pear with groups of spines. Panel b: a pea leaf with two pairs "
            "of leaflets and curled tendrils at the tip. Panel c: a leaf blade that runs out into a thin thread and ends in a green "
            "pitcher with a lid. Panel d: a green stalk with two reddish lobes, teeth on their edges and three hairs on each lobe.")
def four(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.74, 0.78)
    cactus(a)
    a.caption = "spines of a cactus"
    pea(b)
    b.caption = "tendrils of a pea"
    pitcher(d)
    say(d, -0.30, 0.0, "tendril", pos="left")
    lead(d, (-0.28, 0.0), (0.01, 0.06))

    d.caption = "pitcher with a lid"
    snap(e)
    say(e, 1.24, 0.62, "hair", pos="left")
    lead(e, (0.84, 0.533), (0.48, 0.13))
    e.caption = "snap trap"
