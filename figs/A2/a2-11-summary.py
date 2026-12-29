"""A2, Chapter 11, fig:a2-11-summary (summary.md). The chapter in three pictures. The curves of the memory show the shape only: no numbers."""

import numpy as np

from _a2_11 import BLOOD, CELL, GLAND, LYMPH, NUCLEUS, lead, lobes, oval, rod, say, vessel, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
M, T = 1.65, 2.35


@figure("a2-11-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. The stream: fluid leaves a blood capillary, enters a lymph vessel with valves, passes a node and flows into a vein. The eaters: a cell wraps a rod-shaped bacterium. The memory: two "
            "curves against time; after the first meeting the crowd of fitting cells rises late and low, after the second it rises early and high.")
def summary(a, b, d):
    for c, words in ((a, "the stream"), (b, "the eaters"), (d, "the memory")):
        c.view(0, M, 0, T)
        c.caption = words
    # a: capillary below, lymph vessel up, node, vein above
    a.polygon([(0.02, 0.24), (M - 0.02, 0.24), (M - 0.02, 0.42), (0.02, 0.42)], fill=BLOOD, color="ink", width=0.9)
    say(a, M / 2, 0.10, "capillary")
    for x in (0.30, 0.52, 1.10, 1.34):
        u = x + (0.10 if x < 0.8 else -0.10)
        a.arrow((x, 0.45), (u, 0.68), color="water", width=1.7)
    vessel(a, [(0.82, 0.72), (0.82, 1.00), (0.82, 1.36)], (0.24, 0.28, 0.20, 0.28, 0.20), valves=(0.45,))
    a.polygon(sh.tube([(0.82, 0.74), (0.82, 0.76)], 0.24), fill=LYMPH, color=None)
    a.path([(0.70, 0.74)] + [(0.82 + 0.12 * np.cos(g), 0.73 + 0.10 * np.sin(g)) for g in np.linspace(np.pi, 2 * np.pi, 14)] + [(0.94, 0.74)], color="ink", width=0.9)
    vessel(a, [(0.82, 1.60), (0.82, 1.80), (0.82, 2.04)], 0.18, valves=(0.45,))
    a.polygon(oval(0.82, 1.52, 0.30, 0.20), fill=GLAND, color="ink", width=1.0)
    for u in (-0.15, 0.0, 0.15):
        a.circle((0.82 + u, 1.55 - abs(u) * 0.3), 0.055, fill=NUCLEUS, color="dna", width=0.6, n=20)
    a.polygon([(0.02, 2.02), (M - 0.02, 2.02), (M - 0.02, 2.24), (0.02, 2.24)], fill=BLOOD, color="ink", width=0.9)
    a.polygon([(0.735, 1.98), (0.905, 1.98), (0.905, 2.05), (0.735, 2.05)], fill=LYMPH, color=None)
    a.arrow((1.02, 2.13), (1.42, 2.13), color="white", width=1.8)
    say(a, 0.08, 1.84, "vein", pos="right")
    say(a, 1.16, 1.52, "node", pos="right")
    say(a, 1.00, 1.04, "lymph", pos="right")
    # b: the eater
    b.spline(list(sh.union([oval(0.62, 1.22, 0.56, 0.54), sh.tube(sh.spline([(0.98, 1.56), (1.26, 1.60), (1.50, 1.46)], 8), 0.19), sh.tube(sh.spline([(0.98, 0.88), (1.26, 0.84), (1.50, 0.98)], 8), 0.19)], 0.014, 2.0, n=90)),
             closed=True, fill=CELL, color="ink", width=1.3)
    lobes(b, 0.44, 1.22, 0.44)
    rod(b, 1.33, 1.22, 0.24, 70)
    say(b, 0.62, 2.08, "phagocyte")
    lead(b, (0.62, 1.96), (0.62, 1.62))
    say(b, 1.18, 0.36, "bacterium")
    lead(b, (1.24, 0.48), (1.32, 1.08))
    # c: the memory
    d.arrow((0.14, 0.30), (0.14, 2.24), width=1.2)
    d.arrow((0.14, 0.30), (M - 0.02, 0.30), width=1.2)
    say(d, M - 0.02, 0.14, "time", pos="left")
    say(d, 0.22, 2.12, "fitting cells", pos="right")
    t = np.linspace(0, 1, 60)

    def rise(late, high, x0):
        y = high * np.exp(-((t - late) / np.where(t < late, 0.17, 0.42)) ** 2)
        y = y - y[0] * (1 - t)
        return np.stack([x0 + 0.68 * t, 0.36 + y], 1)

    d.path(rise(0.68, 0.48, 0.16), color="dna", width=1.9)
    d.path(rise(0.36, 1.42, 0.90), color="accent", width=1.9, dash="dashed")
    for x, n in ((0.18, "first"), (0.92, "second")):
        d.arrow((x + 0.02, 0.58 if n == "first" else 0.66), (x + 0.02, 0.38), width=1.3)
    say(d, 0.48, 1.06, "first")
    say(d, 0.86, 1.62, "second")
