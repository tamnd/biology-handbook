"""L5, Chapter 9, fig:l5-09-leaf-mine (04-written-on-a-leaf.md). One citrus leaf with the mine of a leafminer, and a slice."""

import numpy as np

from _l5_09 import LEAFLINE, closed, even, leaf, mark, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 5                # the five numbers are the steps of mech:l5-09-mine-story
W, H = w(1), 3.45
GREEN = tint("plastid", 0.45)
THREAD = tint("membrane", 0.05)


@figure("l5-09-leaf-mine", size=(W, H), aspect="equal",
        alt="A leaf with a winding mine that starts as a hair line, gets wider, carries a thin dark thread and ends at a rolled margin. Five numbers mark the steps. "
            "Below, a slice through the leaf shows a flat larva between the upper and the lower skin.")
def leaf_mine(c):
    c.view(0, W, 0, H)
    L, x0, y0 = 3.95, 0.62, 2.18
    q = put(x0, y0, L)
    leaf(c, q, fill=tint("plastid", 0.62), width=1.0, veins=8)
    # the mine, in the upper half of the leaf, from the egg to the margin
    way = [(0.30, 0.020), (0.345, 0.060), (0.30, 0.105), (0.355, 0.150), (0.405, 0.090), (0.41, 0.030), (0.465, 0.035), (0.475, 0.115), (0.50, 0.170), (0.545, 0.120),
           (0.545, 0.050), (0.605, 0.035), (0.635, 0.105), (0.685, 0.135), (0.715, 0.065), (0.775, 0.040), (0.815, 0.085), (0.832, 0.112)]
    p = even(way, 200)
    t = np.linspace(0, 1, 200)
    wide = 0.003 + 0.034 * t ** 0.9
    c.polygon(q(sh.tube(p, wide)), fill="white", color=LEAFLINE, width=0.6)
    c.path(q(p[70:192]), color=THREAD, width=1.1)
    # the rolled margin
    c.polygon(q(closed((0.765, 0.158), (0.80, 0.112), (0.86, 0.080), (0.905, 0.058), (0.915, 0.072), (0.87, 0.112), (0.81, 0.150))), fill=tint("plastid", 0.25), color=LEAFLINE, width=1.0)
    c.path(q(even([(0.79, 0.142), (0.845, 0.105), (0.898, 0.070)], 12)), color=LEAFLINE, width=0.6)
    c.polygon(q(oval(0.30, 0.017, 0.006, 0.0075)), fill="ink", color=None)
    c.polygon(q(oval(0.902, 0.062, 0.0065, 0.009)), fill="ink", color=None)
    names = [((0.30, 0.017), (0.95, 3.28), 1, "egg"), ((0.352, 0.150), (1.66, 3.28), 2, "hair line"), ((0.685, 0.150), (2.72, 3.28), 3, "wide line"),
             ((0.80, 0.150), (3.86, 3.28), 4, "rolled"), ((0.905, 0.066), (4.55, 2.85), 5, "empty")]
    for at, (x, y), k, words in names:
        a = q([at])[0]
        c.segment((x, y - 0.12), a, color="ink", width=0.6)
        mark(c, x, y, k)
        say(c, x + 0.12, y, words, pos="right")
    # the slice through the leaf, seen from the side; the lower skin is above in the drawing of the leaf
    left, right, low, top = 1.30, 3.98, 0.22, 1.02
    c.polygon([(left, low), (right, low), (right, top), (left, top)], fill=tint("plastid", 0.86), color=None)
    skin = 0.075
    n = 16
    step = (right - left) / n
    for y in (low, top - skin):
        for k in range(n):
            c.polygon([(left + k * step, y), (left + (k + 1) * step, y), (left + (k + 1) * step, y + skin), (left + k * step, y + skin)], fill="white", color=LEAFLINE, width=0.7)
    a, b = 1.86, 3.40                               # the mine lies between these two places, under the lower skin
    for k in range(26):
        x = left + 0.052 + k * (right - left - 0.104) / 25
        c.polygon(put(x, top - skin - 0.145, 1, 90)(sh.capsule(0.27, 0.082)), fill=GREEN, color=LEAFLINE, width=0.5)
    rs = np.random.RandomState(4)
    for k in range(15):
        x = left + 0.10 + k * (right - left - 0.2) / 14
        if a - 0.05 < x < b + 0.05:
            continue
        for y in (0.385, 0.525):
            c.polygon(oval(x + rs.uniform(-0.02, 0.02), y + rs.uniform(-0.02, 0.02), 0.082, 0.060), fill=GREEN, color=LEAFLINE, width=0.5)
    c.polygon(closed((a, 0.31), (a + 0.12, 0.52), (2.6, 0.57), (b - 0.12, 0.52), (b, 0.31), (2.6, 0.297)), fill="white", color=LEAFLINE, width=0.7)
    # the larva: flat, head at the right
    body = closed((2.02, 0.40), (2.20, 0.47), (2.60, 0.49), (2.95, 0.47), (3.12, 0.42), (3.10, 0.35), (2.90, 0.325), (2.55, 0.315), (2.20, 0.325))
    c.polygon(body, fill=tint("rna", 0.72), color="ink", width=0.8)
    for x in np.linspace(2.22, 2.94, 8):
        c.path([(x, 0.335), (x + 0.015, 0.40), (x, 0.465)], color="ink", width=0.4)
    c.polygon(closed((3.09, 0.35), (3.24, 0.36), (3.26, 0.39), (3.22, 0.42), (3.10, 0.42), n=5), fill=tint("membrane", 0.2), color="ink", width=0.6)
    say(c, right + 0.10, top - skin / 2, "upper skin", pos="right")
    say(c, right + 0.10, low + skin / 2, "lower skin", pos="right")
    say(c, left - 0.42, 0.42, "larva")
    c.segment((left - 0.18, 0.42), (2.06, 0.40), color="ink", width=0.6)
    say(c, left - 0.10, 0.98, "a slice", pos="left")
