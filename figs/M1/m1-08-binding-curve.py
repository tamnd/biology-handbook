"""M1, Chapter 8, fig:m1-08-binding-curve (section 1). The oxygen curve of horse myoglobin, and 25 pockets at three pressures."""

import random

from _m1_08 import Plot, inch, one_pocket, protein, say
from bhb.figlib import figure

W, H = 5.29, 2.85
P50 = 2.39
SHOWN = (P50, 10.0, 30.0)


@figure("m1-08-binding-curve", size=(W, H),
        alt="Left, share of full pockets, 0 to 1, against the partial pressure of oxygen, 0 to 40 mmHg. The curve rises steeply and bends over towards 1. Dashed "
            "lines mark the half point at 2.39. Right, three squares of 25 pockets: at 2.39 mmHg 12 are full, at 10 mmHg 20, at 30 mmHg 23.")
def binding_curve(c):
    inch(c, W, H)
    f = Plot(c, (0.42, 0.56, 3.30, 2.36), (0, 40), (0, 1))
    c.path([f(0, 1), f(40, 1)], color="light", width=0.8)
    f.axes([0, 10, 20, 30, 40], [0, 0.5, 1], "partial pressure of oxygen (mmHg)", "share of full pockets")
    f.guide((0, 0.5), (P50, 0.5), (P50, 0))
    f.curve(lambda x: one_pocket(x, P50), 0, 40)
    for x in SHOWN:
        f.dot(x, one_pocket(x, P50), color="accent", r=2.8)
    say(c, f(P50, 0)[0] + 0.06, f(0, 0.10)[1], "2.39", pos="right", color="accent", gap=0)
    rng = random.Random(8)
    for k, x in enumerate(SHOWN):
        n = int(25 * one_pocket(x, P50))
        assert n == (12, 20, 23)[k]
        full = set(rng.sample(range(25), n))
        x0, y0 = 3.72, 2.02 - 0.88 * k
        for i in range(25):
            protein(c, x0 + 0.155 * (i % 5), y0 + 0.62 - 0.155 * (i // 5) + 0.02, 0.066, full=i in full, width=0.5)
        say(c, x0 + 0.80, y0 + 0.44, f"{x:g} mmHg", pos="right", gap=0)
        say(c, x0 + 0.80, y0 + 0.22, f"{n} of 25", pos="right", gap=0)
