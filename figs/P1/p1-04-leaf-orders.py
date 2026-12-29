"""P1, Chapter 4, fig:p1-04-leaf-orders (section 6). Four orders of leaves, seen from above, with exact angles."""

import math

import numpy as np

from _p1_04 import LEAF, SOFT, blade, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
R = 0.74


def plan(c, angles, radii, numbers, spiral=False, wide=0.24, mark=(), back=0.12):
    c.view(-1.28, 1.28, -0.78, 0.78)
    for a, r, n in zip(angles, radii, numbers, strict=True):
        blade(c, (0, 0), a, r, wide, veins=0, fill=tint("plastid", 0.36) if n in mark else tint("plastid", 0.66), width=0.8, peak=0.60, rib=False)
    c.circle((0, 0), 0.27 if spiral else 0.09, fill="white", color="ink", width=0.8)
    if spiral:
        k = len(angles)
        s = np.linspace(0, k - 1, 40 * k)
        q = np.linspace(0.225, 0.06, len(s))
        a = np.radians(np.interp(s, range(k), angles))
        c.path(np.stack([q * np.cos(a), q * np.sin(a)], 1), color="ink", width=0.7)
        for j in range(k):
            u = 0.225 - 0.165 * j / (k - 1)
            c.circle((u * math.cos(math.radians(angles[j])), u * math.sin(math.radians(angles[j]))), 0.022, fill="plastid", color=None, n=20)
    for a, r, n in zip(angles, radii, numbers, strict=True):
        t = math.radians(a)
        c.text(((r - back) * math.cos(t), (r - back) * math.sin(t)), str(n), pos="center")


@figure("p1-04-leaf-orders", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four plans of a shoot seen from above, with the oldest leaf outermost. Panel a: half a turn, leaves 1 to 6 in two rows on the left and the right, as in rice. Panel "
            "b: pairs of leaves that cross, three pairs, as in basil. Panel c: two fifths of a turn, leaves 1 to 6, with leaf 6 on the same line as leaf 1, as in oak. "
            "Panel d: three eighths of a turn, leaves 1 to 9, with leaf 9 on the same line as leaf 1, as in poplar. In c and d a thin spiral with a dot for each leaf runs in the middle.")
def orders(a, b, d, e):
    plan(a, [180 * k for k in range(6)], [1.20, 1.20, 0.86, 0.86, 0.52, 0.52], range(1, 7), wide=0.26, back=0.17)
    a.caption = "1/2, as in rice"
    plan(b, [0, 180, 90, 270, 0, 180], [0.76, 0.76, 0.70, 0.70, 0.42, 0.42], [1, 1, 2, 2, 3, 3], wide=0.34)
    b.caption = "crossed pairs, as in basil"
    plan(d, [90 + 144 * k for k in range(6)], [0.76, 0.72, 0.68, 0.64, 0.62, 0.50], range(1, 7), spiral=True, wide=0.28, mark=(1, 6))
    d.caption = "2/5, as in oak"
    plan(e, [90 + 135 * k for k in range(9)], [0.76, 0.74, 0.71, 0.68, 0.65, 0.62, 0.59, 0.57, 0.50], range(1, 10), spiral=True, wide=0.24, mark=(1, 9))
    e.caption = "3/8, as in poplar"
    _ = LEAF, SOFT, R
