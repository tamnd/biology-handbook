"""A2, Chapter 12, fig:a2-12-one-breath. Four moments of a breath, and three curves over the same five seconds.

A simple model gives the curves. The gap has two parts: the pull of the stretched lung, from -4 to -6 mmHg, and the pressure in the air
sacs, which drives the air. The muscles set the gap, and the air follows with a time constant of TAU seconds."""

import math

import numpy as np

from _a2_12 import Plot, chest, inch, number, say, w
from bhb.figlib import figure

PANELS = 4
ALT = ("Top: four small chests with a lung and the diaphragm under it, one for each step: rest with the dome high, in with the dome on its way down and an arrow of air inwards, full with the dome low, out with the dome on its way up and an arrow outwards. "
       "Below: three curves over five seconds. The volume of air in a breath rises from 0 to half a litre at two seconds and falls back. The pressure in the air sacs dips to minus 1 and then rises to plus 1. "
       "The pressure in the gap falls from minus 4 to minus 6 and comes back.")
W, H = w(1), 3.60
TAU = 0.40


def model():
    """Time, volume in litres, pressure in the sacs and pressure in the gap in mmHg."""
    t = np.linspace(0, 5, 5001)
    dt = t[1] - t[0]
    ease = lambda u: 0.5 * (1 - math.cos(math.pi * min(max(u, 0), 1)))
    want = np.array([ease(a / 0.95) - ease((a - 2.0) / 1.0) for a in t])     # what the muscles ask for, from 0 to 1
    v = np.zeros_like(t)
    for k in range(1, len(t)):
        v[k] = v[k - 1] + dt * (want[k - 1] - v[k - 1]) / TAU
    sacs = -2 * (want - v)
    return t, 0.5 * v, sacs, -4 - 2 * want


@figure("a2-12-one-breath", size=(W, H), alt=ALT)
def one_breath(c):
    inch(c, W, H)
    t, v, sacs, gap = model()
    marks = (0.0, 0.62, 2.0, 2.62)
    low = [v[int(1000 * m)] / 0.5 for m in marks]
    x0, x1 = 0.52, 5.12
    for k, (m, name) in enumerate(zip(marks, ("rest", "in", "full", "out"), strict=True)):
        x = 0.72 + 1.28 * k
        chest(c, x, 2.66, 0.90, low=(0, 0.5, 1, 0.5)[k], full=low[k])
        number(c, x - 0.40, 3.42, k + 1)
        say(c, x + 0.40, 3.42, name)
        if k in (1, 3):
            a, b = (3.58, 3.37) if k == 1 else (3.37, 3.58)
            c.path([(x + 0.12, a), (x + 0.12, b)], width=1.5, color="ink", arrow="->")
    rows = ((1.96, 2.40, (0, 0.55), v, (0, 0.5), "air of the breath, L", ("0", "0.5")),
            (1.18, 1.62, (-1.15, 1.15), sacs, (-1, 0, 1), "pressure in the air sacs, mmHg", (r"$-1$", "0", "1")),
            (0.42, 0.84, (-6.2, -3.8), gap, (-6, -4), "pressure in the gap, mmHg", (r"$-6$", r"$-4$")))
    for y0, y1, yr, curve, ticks, name, words in rows:
        p = Plot(c, (x0, y0, x1, y1), (0, 5), yr)
        c.path([p(0, 0) if yr[0] < 0 < yr[1] else (x0, y0), p(5, 0) if yr[0] < 0 < yr[1] else (x1, y0)], width=0.6, color="mutedtext")
        c.path([(x0, y0), (x0, y1)], width=0.8)
        for q, s in zip(ticks, words, strict=True):
            c.segment(p(0, q), (x0 - 0.04, p(0, q)[1]), width=0.7)
            c.label((x0 - 0.05, p(0, q)[1]), s, pos="left", tick=True)
        for m in marks[1:]:
            c.path([p(m, yr[0]), p(m, yr[1])], color="mutedtext", width=0.6, dash="dashed")
        c.path([p(a, b) for a, b in zip(t[::20], curve[::20], strict=True)], color="accent", width=1.9)
        say(c, x1 + 0.05, y1 + 0.11, name, pos="left", gap=0)
    for k, m in enumerate(marks):
        number(c, p(m, 0)[0], 2.52, k + 1)
    for s in range(6):
        c.segment((p(s, 0)[0], 0.42), (p(s, 0)[0], 0.38), width=0.7)
        c.label((p(s, 0)[0], 0.37), str(s), pos="below", tick=True)
    say(c, (x0 + x1) / 2, 0.08, "time, s")
