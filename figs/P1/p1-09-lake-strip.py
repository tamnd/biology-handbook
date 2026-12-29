"""P1, Chapter 9, fig:p1-09-lake-strip (06-when-fertilizer-reaches-the-lake.md). One lake in four steps, from clear water to deep water without oxygen."""

import numpy as np

from _p1_09 import GREEN, GREY, PALE, SICK, WATER, fish, line, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.5
PW, PH = 2.56, 1.70


def basin(x, y, top=1.0):
    """The bed of the lake from the left shore to the right one, up to the height top."""
    p = sh.spline([(0.62, 1.08), (0.80, 0.72), (1.10, 0.36), (1.60, 0.26), (2.05, 0.40), (2.32, 0.74), (2.50, 1.08)], 10)
    return p + [x, y]


def lake(c, x, y, k):
    bed = basin(x, y)
    s = y + 1.02
    water = bed[bed[:, 1] <= s]
    c.polygon(np.vstack([water, [[water[-1][0], s], [water[0][0], s]]]), fill=WATER, color=None)
    if k == 3:
        deep = bed[bed[:, 1] <= y + 0.60]
        c.polygon(deep, fill=tint("ink", 0.72), color=None)
    layer = {1: 0.13, 2: 0.24, 3: 0.24}.get(k)
    if layer:
        q = bed[(bed[:, 1] <= s) & (bed[:, 1] >= s - layer)]
        l, r = q[q[:, 0] < x + 1.5], q[q[:, 0] > x + 1.5]
        c.polygon(np.vstack([l, r]), fill=tint("plastid", 0.45 if k == 1 else 0.20), color=None)
    c.path([(water[0][0], s), (water[-1][0], s)], color="water", width=0.8)
    c.path(np.vstack([[[x + 0.06, y + 1.30]], bed[:1], bed]), color="ink", width=1.2)
    for d in (0.12, 0.26, 0.40):                                    # the field
        for e in (-0.03, 0.0, 0.03):
            c.path([(x + d, y + 1.28 - 0.36 * d), (x + d + e, y + 1.43 - 0.36 * d)], color="plastid", width=1.0)
    if k < 3:                                                       # plants on the bottom
        for u in (1.05, 1.22, 1.42, 1.75, 1.95):
            v = float(np.interp(u + x, bed[:, 0], bed[:, 1]))
            h = 0.30 if k < 2 else 0.17
            for m in (-1, 0, 1):
                line(c, (x + u, v), (x + u + 0.02 * m, v + 0.6 * h), (x + u + 0.06 * m, v + h), color=GREEN if k < 2 else tint("wall", 0.40), width=1.3)
    if k >= 2:                                                      # dead algae on their way down
        r = np.random.RandomState(4)
        for _ in range(26 if k == 2 else 50):
            u = 1.0 + 1.1 * r.rand()
            v = float(np.interp(u + x, bed[:, 0], bed[:, 1]))
            t = v + 0.05 + (s - 0.30 - v) * r.rand()
            if k == 3 and t < y + 0.66:
                continue
            c.circle((x + u, t), 0.014, fill=GREY, color=None)


@figure("p1-09-lake-strip", size=(W, H), aspect="equal",
        alt="Four panels of the same lake in section. (a) A clear lake with plants on the bottom and two fish, and an arrow from a field into the water with N and P. (b) A thin "
            "green layer at the top. (c) The green layer is thick, small specks sink, and the bottom plants are thin and pale. (d) The deep water is grey, with rod-shaped "
            "bacteria on the bottom and the words no oxygen; a fish lies dead on the bottom.")
def lake_strip(c):
    c.view(0, W, 0, H)
    names = ("(a)~rain brings N and P", "(b)~algae multiply", "(c)~they die and sink", "(d)~bacteria use up oxygen")
    for k in range(4):
        x, y = (k % 2) * (W - PW), H - (k // 2 + 1) * PH - (k // 2) * 0.06
        lake(c, x, y, k)
        say(c, x + PW / 2, y + 0.10, names[k])
        if k == 0:
            line(c, (x + 0.52, y + 1.42), (x + 0.80, y + 1.32), (x + 0.98, y + 0.94), color="accent", width=1.8, arrow="->")
            say(c, x + 1.06, y + 1.36, "N, P")
        if k < 2:
            fish(c, x + 1.55, y + 0.70, 0.30)
            fish(c, x + 2.12, y + 0.80, 0.26, flip=True)
        if k == 2:
            fish(c, x + 2.06, y + 0.62, 0.26, flip=True)
        if k == 3:
            for u, a in ((1.12, 10), (1.24, -40), (1.36, 15), (1.86, 30), (1.97, -10), (2.05, 40)):
                v = float(np.interp(u + x, basin(x, y)[:, 0], basin(x, y)[:, 1])) + 0.05
                c.polygon(sh.place(sh.capsule(0.085, 0.034), (x + u, v), a, 1.0), fill="white", color="ink", width=0.6)
            fish(c, x + 1.62, y + 0.33, 0.30, dead=True, color=tint("ink", 0.15))
            say(c, x + 1.62, y + 0.50, "no oxygen")
