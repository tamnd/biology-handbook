"""A2, Chapter 5, fig:a2-05-motor-unit (section 5). A small and a large motor unit in one muscle. Not to scale."""

import numpy as np

from _a2_05 import PALE, SHADE, WORK, cell, hexes, oval, say, tube, w
from bhb.figlib import figure, tint

W, H = w(1), 3.0
ALT = ("At the left a cut through the spinal cord with two nerve cells, one small and one large. A thread runs from each to the right, into a bundle of muscle "
       "fibres seen from the end. The thread of the small cell splits into 4 branches that end on 4 pale marked fibres. The thread of the large cell splits into "
       "9 branches that end on 9 dark marked fibres. The marked fibres are scattered among many unmarked ones.")
LIGHT, DARK = tint("ink", 0.72), WORK
SMALL = ((-3.0, 1.732), (-0.5, 2.598), (-2.5, 0.866), (-1.0, 0.0))
LARGE = ((-3.0, -1.732), (-3.5, -0.866), (-2.0, -1.732), (-1.5, -2.598), (-0.5, -0.866), (0.5, -2.598), (1.0, -1.732), (0.0, 1.732), (2.0, 0.0))


@figure("a2-05-motor-unit", size=(W, H), aspect="equal", alt=ALT)
def unit(c):
    c.view(0, W, 0, H)
    # the spinal cord, cut across
    x, y = 0.92, 1.50
    c.polygon(oval(x, y, 0.84, 0.66), fill="white", color="ink", width=1.2)
    for m in (1, -1):      # the grey part: a wide horn on each side, a thin one behind it, and a bridge. Both cells lie in one horn.
        c.polygon(oval(x + m * 0.36, y - 0.10, 0.27, 0.40), fill=PALE, color=None)
        c.polygon(tube([(x + m * 0.26, y), (x + m * 0.33, y + 0.28), (x + m * 0.42, y + 0.50)], (0.24, 0.16, 0.09)), fill=PALE, color=None)
    c.polygon([(x - 0.3, y - 0.07), (x + 0.3, y - 0.07), (x + 0.3, y + 0.07), (x - 0.3, y + 0.07)], fill=PALE, color=None)
    say(c, x, y + 0.88, "spinal cord")
    # the muscle, seen from the end
    d, at = 0.262, np.array([4.05, 1.48])
    c.circle(at, 1.12, fill=SHADE, color="ink", width=1.0)
    for p in hexes(4, 1.0):
        if np.hypot(*p) < 3.9:
            q = at + p * d
            tone = LIGHT if any(np.hypot(*(p - s)) < 0.05 for s in np.array(SMALL)) else DARK if any(np.hypot(*(p - s)) < 0.05 for s in np.array(LARGE)) else "white"
            c.circle(q, 0.115, fill=tone, color="ink", width=0.6)
    say(c, at[0], 2.80, "muscle fibres, cut across")
    for (sx, sy, r), goal, fork, tone, wide in (((x + 0.36, y + 0.09, 0.062), SMALL, (2.62, 1.98), LIGHT, 1.1), ((x + 0.36, y - 0.25, 0.105), LARGE, (2.58, 0.98), DARK, 1.7)):
        end = np.array(fork)
        line_ = [(sx + r, sy), (sx + 0.6, sy + 0.4 * (end[1] - sy)), end]
        c.spline(line_, color="ink", width=wide)
        for g in goal:
            q = at + np.array(g) * d
            v = q - end
            m = end + 0.45 * v + np.array([0, 0.05 * np.sign(v[1])])
            c.spline([end, m, q], color="ink", width=0.8)
            c.circle(q, 0.038, fill="ink", color=None)
        cell(c, sx, sy, r, tone)
    say(c, 2.05, 2.24, "small unit")
    say(c, 2.05, 0.62, "large unit")
