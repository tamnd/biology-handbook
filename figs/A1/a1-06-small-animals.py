"""A1, Chapter 6, fig:a1-06-small-animals (06-animals-the-size-of-a-full-stop.md). The gastrotrich Lepidodermella squamata, 0.2 mm, a full stop,
0.4 mm, and the rotifer Epiphanes senta, 0.49 mm, at one scale: 0.5 inch for 0.1 mm."""

import math

import numpy as np

from _a1_06 import GREY, bar, lead, put, say, w
from _layers import INNER
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
U = 0.5
SKIN = tint("muted", 0.84)


def gastrotrich(c, x, y):
    """From above, head up. Unit: 0.2 mm."""
    s = 2 * U
    q = put(x, y, s)
    for m in (1, -1):
        for u, v in ((0.085, 0.40), (0.10, 0.34), (0.045, 0.45)):
            c.path(q([(m * u, v), (m * (u + 0.045), v + 0.035), (m * (u + 0.09), v + 0.02)]), color="ink", width=0.5)
        c.polygon(q(sh.tube([(m * 0.045, -0.30), (m * 0.075, -0.38), (m * 0.085, -0.50)], [0.06, 0.035, 0.014])), fill=SKIN, color="ink", width=0.7)
    outline = [(0.0, 0.475), (0.045, 0.46), (0.06, 0.435), (0.095, 0.415), (0.105, 0.38), (0.10, 0.355), (0.115, 0.325), (0.105, 0.29), (0.07, 0.25), (0.075, 0.18), (0.11, 0.03), (0.125, -0.12), (0.105, -0.25), (0.055, -0.335), (0.0, -0.30)]
    outline = outline + [(-u, v) for u, v in outline[-2:0:-1]]
    c.spline(q(outline), closed=True, fill=SKIN, color="ink", width=0.9)
    # the scales: rows of small arcs
    for j, v in enumerate(np.arange(-0.24, 0.24, 0.048)):
        wide = np.interp(v, [-0.30, -0.12, 0.03, 0.25], [0.06, 0.115, 0.10, 0.065])
        n = 6 if j % 2 else 5
        for u in np.linspace(-wide * 0.82, wide * 0.82, n):
            t = np.linspace(-0.2, math.pi + 0.2, 7)
            c.path(q(np.stack([u + 0.019 * np.cos(t), v - 0.026 * np.sin(t)], axis=1)), color="muted", width=0.4)
    c.polygon(q(sh.tube([(0, 0.44), (0, 0.33), (0, 0.17)], 0.034)), fill=INNER, color="ink", width=0.5)
    c.polygon(q(sh.tube([(0, 0.15), (0, 0.0), (0, -0.14), (0, -0.27)], [0.050, 0.060, 0.050, 0.020])), fill=INNER, color="ink", width=0.5)
    return q


def rotifer(c, x, y):
    """From the side, crown up. Unit: 0.49 mm."""
    s = 4.9 * U
    q = put(x, y, s)
    for k, u in enumerate(np.linspace(-0.165, 0.165, 23)):
        v = 0.42 + 0.018 * math.cos(u * 9)
        lean = 0.018 * math.sin(k * 2 * math.pi / 6)
        c.path(q([(u, v), (u * 1.04 + lean * 0.4, v + 0.035), (u * 1.08 + lean, v + 0.062)]), color="ink", width=0.5)
    c.spline(q([(-0.17, 0.415), (-0.09, 0.432), (0.0, 0.435), (0.09, 0.432), (0.17, 0.415), (0.155, 0.37), (0.135, 0.29), (0.150, 0.16), (0.150, 0.02), (0.115, -0.12), (0.060, -0.24), (0.040, -0.36), (0.045, -0.42),
                (0.060, -0.497), (0.022, -0.44), (0.0, -0.435), (-0.014, -0.44), (-0.022, -0.497), (-0.032, -0.42), (-0.032, -0.36), (-0.055, -0.24), (-0.110, -0.12), (-0.145, 0.02), (-0.145, 0.16), (-0.130, 0.29), (-0.155, 0.37)]),
             closed=True, fill=SKIN, color="ink", width=1.0)
    for v in (0.33, 0.24, -0.27, -0.34, -0.41):
        r = np.interp(v, [-0.42, -0.36, -0.24, 0.24, 0.29, 0.37], [0.036, 0.034, 0.055, 0.130, 0.128, 0.148])
        c.spline(q([(-r + 0.004, v), (0, v - 0.010), (r - 0.002, v)]), color="muted", width=0.5)
    # gut: mouth tube, throat with jaws, stomach, rear gut
    c.polygon(q(sh.tube([(0.03, 0.405), (0.02, 0.36), (0.0, 0.31)], [0.050, 0.030, 0.026])), fill=INNER, color="ink", width=0.5)
    c.polygon(sh.place(sh.blob(0.062, 0.052, 0, n=40), q([(0, 0.265)])[0], 0, s), fill="white", color="ink", width=0.9)
    for m in (1, -1):
        c.spline(q([(m * 0.040, 0.272), (m * 0.024, 0.290), (m * 0.005, 0.270)]), color="ink", width=1.4, cap="round")
        c.spline(q([(m * 0.040, 0.262), (m * 0.024, 0.250), (m * 0.005, 0.262)]), color="ink", width=1.0, cap="round")
    c.polygon(q(sh.tube([(0, 0.205), (0.0, 0.18)], 0.024)), fill=INNER, color="ink", width=0.5)
    c.polygon(sh.place(sh.blob(0.080, 0.105, 0, n=40, power=2.3), q([(0, 0.075)])[0], 0, s), fill=INNER, color="ink", width=0.7)
    c.polygon(q(sh.tube([(0, -0.035), (0.005, -0.12), (0.030, -0.21)], [0.050, 0.044, 0.018])), fill=INNER, color="ink", width=0.5)
    return q


@figure("a1-06-small-animals", size=(W, H), aspect="equal",
        alt="Two animals and a full stop drawn to one scale, with a bar of 0.1 millimetres. On the left a gastrotrich of 0.2 millimetres from above: a head with five lobes, "
            "a body with scales, a gut as a straight tube, and two toes with glue tubes. On the right a rotifer of 0.49 millimetres from the side: a crown of hairs on the "
            "head, jaws in the throat, a stomach in green, and a foot with two toes. A large grey dot between them shows a full stop of 0.4 millimetres.")
def small(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "gastrotrich", pos="right")
    x, y = 0.36, 1.98
    q = gastrotrich(c, x, y)
    for (u, v), ly, words in (((0.05, 0.40), 2.62, "head"), ((0.09, 0.10), 2.20, "scales"), ((0.0, -0.10), 1.80, "gut"), ((0.085, -0.46), 1.42, "glue tubes")):
        p = q([(u, v)])[0]
        lead(c, p, (0.80, ly))
        say(c, 0.82, ly, words, pos="right")
    c.circle((2.51, 1.62), 2 * U, fill=GREY, color=None)
    say(c, 2.51, 1.62, "full stop", color="white")
    bar(c, 0.16, 0.16 + U, 0.62, "0.1 mm")
    say(c, W - 0.02, H - 0.12, "rotifer", pos="left")
    x, y = 4.03, 1.56
    q = rotifer(c, x, y)
    for (u, v), ly, words in (((0.165, 0.455), 2.72, "crown"), ((0.035, 0.265), 2.22, "jaws"), ((0.06, 0.07), 1.62, "stomach"), ((0.04, -0.36), 0.62, "foot"), ((0.055, -0.48), 0.32, "toes")):
        p = q([(u, v)])[0]
        lead(c, p, (4.60, ly))
        say(c, 4.62, ly, words, pos="right")
