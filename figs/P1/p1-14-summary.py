"""P1, Chapter 14, fig:p1-14-summary. The chapter on one page."""

import numpy as np

from _p1_14 import OVATE, ROOT, SOIL, STEM, blade, caterpillar, chilli_cut, lumps_on, pod, ray, say, sh, soil, spore, taper, thread, three, w, wasp
from bhb.figlib import figure, tint

W, H = w(1), 3.55
Y = 2.02


def bean(c, x, y):
    soil(c, x - 0.95, x + 0.95, 0.92, y, key="sum", dots=36)
    sides = [[(x, y - 0.12), (x - 0.26, y - 0.24), (x - 0.62, y - 0.56)], [(x, y - 0.18), (x + 0.26, y - 0.30), (x + 0.62, y - 0.60)], [(x, y - 0.40), (x - 0.18, y - 0.58), (x - 0.34, y - 0.92)]]
    for k, p in enumerate(([(x + 0.36, y - 0.38), (x + 0.62, y - 0.34), (x + 0.84, y - 0.48)], [(x + 0.54, y - 0.52), (x + 0.62, y - 0.76), (x + 0.56, y - 0.98)], [(x + 0.02, y - 0.75), (x + 0.20, y - 0.86), (x + 0.32, y - 1.02)])):
        thread(c, p, f"s{k}", width=0.9, sides=3, long=0.13)
    for r in sides:
        taper(c, r, 0.040, tip=0.4)
    taper(c, [(x, y), (x + 0.03, y - 0.4), (x - 0.01, y - 0.98)], 0.06)
    lumps_on(c, sides[0], ((0.36, 1, 0.055), (0.68, -1, 0.048)), 0.035)
    lumps_on(c, sides[2], ((0.45, -1, 0.050),), 0.035)
    up = sh.spline([(x, y - 0.02), (x + 0.02, y + 0.4), (x - 0.02, y + 0.8), (x + 0.01, y + 1.02)], 20)
    at = lambda t: up[int(t * (len(up) - 1))]
    for t, d, s, st in ((0.34, 150, 0.30, 0.26), (0.52, 32, 0.31, 0.25), (0.74, 142, 0.28, 0.20)):
        three(c, at(t), d, s, st)
    c.polygon(sh.tube(up, 0.055 * np.linspace(1, 0.5, len(up))), fill=STEM, color=None)
    three(c, at(0.98), 62, 0.32, 0.05)


def root(c, x, y):
    a = [(x - 0.55, y + 0.10), (x, y), (x + 0.55, y + 0.06)]
    return a


@figure("p1-14-summary", size=(W, H), aspect="equal",
        alt="A bean plant in the middle, half above and half below the soil. Around it are four small pictures with labels: a chilli with the words acts on nerves, not on all; a leaf with "
            "bite marks, scent and a wasp with the words scent after a bite; a lump on the root with the words sugar for nitrogen; and threads on the root with the words sugar for "
            "phosphate. Below stands a balance with the words cost and gain.")
def summary(c):
    c.view(0, W, 0, H)
    bean(c, W / 2, Y)
    L, R = 0.80, W - 0.80
    chilli_cut(c, L - 0.26, 3.08, 0.36, width=0.9)
    pod(c, (L + 0.28, 3.46), -72, 0.76)
    say(c, L, 2.52, "acts on nerves,")
    say(c, L, 2.33, "not on all")
    q = blade(c, OVATE, (R - 0.66, 2.80), 6, 1.06, wide=0.8, bites=((0.42, 0.24, 0.09), (0.57, 0.19, 0.08)))
    caterpillar(c, q([(0.98, 0.02), (0.86, 0.09), (0.70, 0.14)]), 0.075, n=7)
    for u, v in ((-0.28, 3.18), (-0.16, 3.33), (-0.02, 3.20), (0.10, 3.36), (0.20, 3.22)):
        c.circle((R + u, v), 0.018, fill="accent", color=None)
    wasp(c, (R + 0.52, 3.32), 0.28, deg=-12, mirror=True)
    say(c, R, 2.42, "scent after a bite")
    a = root(c, L, 1.60)
    taper(c, a, 0.09, tip=0.8, color="ink", width=0.6)
    lumps_on(c, a, ((0.20, 1, 0.11), (0.48, -1, 0.125), (0.76, 1, 0.105)), 0.075)
    say(c, L, 1.16, "sugar for nitrogen")
    a = root(c, R, 1.66)
    for k, p in enumerate(([(-0.30, 0.04), (-0.38, 0.18), (-0.56, 0.28)], [(0.02, 0.02), (0.08, 0.18), (-0.04, 0.32)], [(0.30, 0.03), (0.40, 0.18), (0.60, 0.26)], [(-0.16, 0.0), (-0.26, -0.16), (-0.46, -0.24)],
                           [(0.18, 0.0), (0.24, -0.16), (0.42, -0.27)])):
        thread(c, [(R + u, 1.66 + v) for u, v in p], f"r{k}", width=1.1, sides=3, long=0.15)
    taper(c, a, 0.09, tip=0.8, color="ink", width=0.6)
    spore(c, R - 0.57, 1.95, 0.035)
    spore(c, R + 0.62, 1.93, 0.035)
    say(c, R, 1.16, "sugar for phosphate")
    x = W / 2
    c.polygon([(x, 0.56), (x - 0.13, 0.08), (x + 0.13, 0.08)], fill=tint("muted", 0.6), color="ink", width=0.9)
    c.path([(x - 1.15, 0.58), (x + 1.15, 0.58)], color="ink", width=2.2)
    c.circle((x, 0.58), 0.045, fill="white", color="ink", width=1.0)
    for m, words in ((-1, "cost"), (1, "gain")):
        p = x + m * 1.05
        c.path([(p - 0.42, 0.20), (p, 0.58), (p + 0.42, 0.20)], color="ink", width=0.8)
        c.polygon([(p - 0.46, 0.20), (p + 0.46, 0.20), (p + 0.32, 0.08), (p - 0.32, 0.08)], fill=tint("muted", 0.75), color="ink", width=0.9)
        say(c, p, 0.31, words)
