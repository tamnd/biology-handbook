"""A2, Chapter 3, fig:a2-03-sweat-gland (05-sweat-and-warm-skin.md). One sweat gland, and how much sweat must dry to carry heat away.

Heat of evaporation of sweat 2,426 J for each gram (ref gagnon2013, from wenger1972). The three points are the three rates of heat of ref gagnon2013."""

import numpy as np
from _a2_03 import BLOOD, DERMIS, WATERP, coil, darker, drop, horny, lead, living, say, w, wave

from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.25
NEED = {q: q * 3600 / 2426 for q in (200, 350, 500)}
assert [round(v) for v in NEED.values()] == [297, 519, 742]


@figure("a2-03-sweat-gland", size=(W, H), aspect="equal",
        alt="Left, one sweat gland in the skin. A tangled coil lies deep in the dermis with a red vessel wound round it. From the coil a duct rises through the dermis and the epidermis and ends in a drop on the surface. "
            "Right, a plot. Across: heat to lose, from 0 to 600 watts. Up: sweat that must dry in an hour, from 0 to 900 grams. The line is straight from zero. Three points lie at 200, 350 and 500 watts.")
def gland(c):
    c.view(0, W, 0, H)
    x0, x1, top, low = 0.06, 1.36, 2.62, 0.30
    f = lambda x: wave(x, 2.26, 0.12, 0.44, 0.20)
    xs = np.linspace(x0, x1, 120)
    c.polygon(np.vstack([[(x0, low), (x1, low)], np.stack([xs, f(xs)], axis=1)[::-1]]), fill=DERMIS, color=None)
    living(c, x0, x1, f, top - 0.09, 0.085, seed=6, width=0.4)
    horny(c, x0, x1, top - 0.09, top, 6, 0.3, seed=3)
    q = coil(0.66, 0.78, 0.38, 0.30, turns=4)
    for a, b, p in ((0.30, 0.42, 0.0), (0.24, 0.36, 1.1)):
        t = np.linspace(0, 2 * np.pi, 60)
        c.path(np.stack([0.66 + (0.40 + a * 0.16) * np.cos(t), 0.78 + b * np.sin(t + p)], axis=1), color=BLOOD, width=1.6)
    edge = darker("#2493B8", 0.2)
    duct = [tuple(q[-1]), (1.04, 1.25), (0.84, 1.55), (0.90, 1.95), (0.84, 2.25), (0.90, 2.42), (0.86, top)]
    for p, a, b in ((q, 5.6, 3.6), (duct, 4.0, 2.2)):
        (c.path if p is q else c.spline)(p, color=edge, width=a)
        (c.path if p is q else c.spline)(p, color=WATERP, width=b)
    c.polygon(drop(0.86, top + 0.09, 0.085), fill=WATERP, color=edge, width=1.0)
    c.path([(x0, low), (x1, low), (x1, top), (x0, top), (x0, low)], color="ink", width=0.8)
    for y, words, to in ((top + 0.13, "drop", (0.97, top + 0.11)), (1.72, "duct", (0.90, 1.72)), (0.92, "coil", (1.03, 0.92)), (0.48, "vessel", (0.98, 0.52))):
        say(c, 1.48, y, words, pos="right")
        lead(c, (1.47, y), to)
    say(c, (x0 + x1) / 2, 0.14, "Not to scale")
    # the plot
    b0 = 2.92
    g = ph.Frame(c, (0, 600), (0, 900), box=(b0, 0.56, W - 0.10, 2.62))
    for v in (0, 300, 600, 900):
        c.segment(g(0, v), g(600, v), color="light", width=0.6)
        c.text(tuple(g(0, v) - (0.07, 0)), str(v), pos="left", gap=0)
    for v in (0, 200, 400, 600):
        c.segment(g(v, 0), g(v, 0) - (0, 0.05), color="ink", width=0.8)
        c.text(tuple(g(v, 0) - (0, 0.17)), str(v), pos="center")
    c.path([g(0, 900), g(0, 0), g(600, 0)], color="ink", width=1.0)
    c.path([g(0, 0), g(600, 600 * 3.6 / 2.426)], color="ink", width=1.8)
    for q_, v in NEED.items():
        c.circle(tuple(g(q_, v)), 0.05, fill="ink", color=None)
    say(c, b0 - 0.38, 2.84, "sweat that must dry (g in an hour)", pos="right", gap=0)
    say(c, (b0 + W - 0.10) / 2, 0.14, "heat to lose (W)")
