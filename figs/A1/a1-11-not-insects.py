"""A1, Chapter 11, fig:a1-11-not-insects (section 2). A beetle, a spider, a woodlouse, a millipede and a springtail from above."""

import numpy as np

from _a1_11 import DARK, GREY, PALE, bare_beetle, closed, curve, head, line, mirror, oval, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.40
XS = [0.55, 1.62, 2.72, 3.74, 4.74]
Y = 1.24


def legs(c, q, sets, width=1.2):
    for pts in sets:
        for m in (1, -1):
            line(c, *q(np.array(pts) * [m, 1]), width=width)


def spider(c, q):
    legs(c, q, [[(0.08, 0.22), (0.20, 0.48), (0.24, 0.72), (0.18, 0.84)], [(0.10, 0.18), (0.32, 0.36), (0.44, 0.52), (0.46, 0.64)],
                [(0.10, 0.12), (0.30, 0.10), (0.40, 0.0), (0.42, -0.08)], [(0.08, 0.08), (0.30, -0.12), (0.40, -0.42), (0.42, -0.58)]])
    legs(c, q, [[(0.04, 0.28), (0.09, 0.38), (0.06, 0.46)]], 1.6)
    c.polygon(q(mirror([(0, 0.06), (0.16, 0.0), (0.27, -0.16), (0.22, -0.38), (0.08, -0.52), (0, -0.54)])), fill=GREY, color="ink", width=0.9)
    c.polygon(q(mirror([(0, 0.32), (0.07, 0.31), (0.13, 0.20), (0.11, 0.06), (0, 0.03)])), fill=PALE, color="ink", width=0.9)
    for x, y, a, b in ((0, -0.05, 0.022, 0.045), (0, -0.16, 0.022, 0.045), (0, -0.28, 0.022, 0.05), (-0.085, -0.155, 0.04, 0.02), (0.085, -0.155, 0.04, 0.02)):
        c.polygon(q(oval(x, y, a, b, n=20)), fill="white", color=None)
    for x in (-0.03, 0.03):
        c.polygon(q(oval(x, 0.265, 0.016, n=16)), fill="ink", color=None)


def woodlouse(c, q):
    ys = np.linspace(0.26, -0.20, 7)
    for y in ys:
        for m in (1, -1):
            d = 0.10 * (0.05 - y)
            line(c, *q([(0, y), (m * 0.28, y - 0.01), (m * 0.40, y - 0.02 - 1.2 * d)]), width=1.2)
    legs(c, q, [[(0.06, 0.40), (0.16, 0.54), (0.13, 0.68), (0.20, 0.80)]], 1.1)
    c.polygon(q(mirror([(0, 0.47), (0.10, 0.46), (0.15, 0.38), (0.10, 0.32), (0, 0.32)])), fill=GREY, color="ink", width=0.8)
    c.polygon(q(mirror([(0, -0.24), (0.21, -0.26), (0.17, -0.40), (0.09, -0.50), (0, -0.55)])), fill=PALE, color="ink", width=0.8)
    for y, a in ((-0.33, 0.20), (-0.41, 0.16)):
        c.path(q([(-a, y), (0, y + 0.02), (a, y)]), color="ink", width=0.5)
    for y in ys[::-1]:
        t = (y + 0.20) / 0.46
        a = 0.235 + 0.075 * np.sin(np.pi * (0.15 + 0.75 * t))
        c.polygon(q(mirror([(0, y + 0.055), (a * 0.8, y + 0.045), (a, y - 0.01), (a * 0.98, y - 0.065), (a * 0.6, y - 0.045), (0, y - 0.04)], 6)), fill=PALE, color="ink", width=0.8)


def millipede(c, q):
    p = curve([(0.0, 0.62), (0.02, 0.30), (-0.015, -0.10), (0.02, -0.50), (0.0, -0.80)], 121)
    nr = sh.normals(p)
    for j in range(12):
        for e in ((0,) if j < 3 else (-2.4, 2.4)):
            i = int(5 + j * 10 + e)
            for m in (1, -1):
                a = p[i] + nr[i] * m * 0.05
                b = p[i] + nr[i] * m * 0.20 + np.array([0, -0.045])
                c.path(q([a, b]), color="ink", width=0.9)
    line(c, *q([(-0.05, 0.66), (-0.12, 0.76), (-0.17, 0.76)]), width=1.1)
    line(c, *q([(0.02, 0.66), (0.09, 0.76), (0.14, 0.75)]), width=1.1)
    c.polygon(q(oval(-0.02, 0.645, 0.075, 0.065)), fill=DARK, color="ink", width=0.8)
    for j in range(12)[::-1]:
        s = p[j * 10:j * 10 + 11]
        c.polygon(q(sh.tube(s, 0.17 if j < 11 else np.linspace(0.16, 0.08, 11), taper=0.25)), fill=GREY, color="ink", width=0.7)


def springtail(c, q):
    legs(c, q, [[(0.09, 0.26), (0.24, 0.34), (0.27, 0.46)], [(0.10, 0.16), (0.28, 0.14), (0.35, 0.06)], [(0.10, 0.04), (0.27, -0.06), (0.31, -0.20)],
                [(0.05, 0.50), (0.11, 0.62), (0.19, 0.72), (0.24, 0.84)]], 1.2)
    legs(c, q, [[(0.0, -0.42), (0.035, -0.56), (0.10, -0.68), (0.13, -0.80)]], 1.7)
    c.polygon(q(mirror([(0, 0.52), (0.09, 0.50), (0.125, 0.41), (0.08, 0.32), (0, 0.31)])), fill=PALE, color="ink", width=0.9)
    c.polygon(q(mirror([(0, 0.02), (0.14, 0.0), (0.18, -0.16), (0.15, -0.36), (0.06, -0.48), (0, -0.50)])), fill=PALE, color="ink", width=0.9)
    for y, a in ((-0.08, 0.165), (-0.16, 0.18), (-0.24, 0.175), (-0.32, 0.16), (-0.40, 0.125)):
        c.path(q([(-a, y), (a, y)]), color="ink", width=0.5)
    c.polygon(q(closed((-0.10, 0.33), (0.10, 0.33), (0.145, 0.18), (0.13, 0.0), (-0.13, 0.0), (-0.145, 0.18))), fill=PALE, color="ink", width=0.9)
    for y in (0.22, 0.11):
        c.path(q([(-0.14, y), (0.14, y)]), color="ink", width=0.5)
    for x in (-0.055, 0.055):
        c.polygon(q(oval(x, 0.43, 0.018, n=16)), fill="ink", color=None)


@figure("a1-11-not-insects", size=(W, H), aspect="equal",
        alt="Five animals seen from above, in a row. Beetle, drawn without its lids: three body parts, six legs, one pair of feelers. Spider: two body parts, eight "
            "legs, no feelers. Woodlouse: an oval of plates, fourteen legs, one pair of long feelers that you see. Millipede: a long body with two pairs of legs "
            "on most rings, one pair of short feelers. Springtail: six legs, one pair of feelers, and a fork under its hind end. A line under each gives the "
            "number of legs.")
def animals(c):
    c.view(0, W, 0, H)
    bare_beetle(c, put(XS[0], Y - 0.06, 1.12))
    spider(c, put(XS[1], Y - 0.08, 1.0))
    woodlouse(c, put(XS[2], Y - 0.04, 1.0))
    millipede(c, put(XS[3], Y + 0.04, 0.96))
    springtail(c, put(XS[4], Y - 0.02, 0.98))
    for x, name, n in zip(XS, ("Beetle", "Spider", "Woodlouse", "Millipede", "Springtail"), ("6 legs", "8 legs", "14 legs", "about 100 legs", "6 legs"), strict=True):
        head(c, x, H - 0.12, name)
        say(c, x, 0.14, n)
