"""F5, Chapter 6, fig:f5-06-enzyme-strip. One flask with an enzyme at four moments. The bars come from the full model;
the counts of molecules are rounded, and the product is not drawn."""

import math
import random

from _f5_06 import CODE, run, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:f5-06-one-flask
ALT = ("Four flasks with ten enzymes and dots of substrate, and under each two bars for substrate and busy enzyme. "
       "1: many dots, no enzyme busy, time 0. 2: nearly as many dots, five busy, 0.05 seconds. 3: half of the dots, "
       "three busy, 18 seconds. 4: one dot, none busy, 60 seconds.")
E0, S0 = 0.2, 30.0
SEATS = [(0.2 + 0.21 * k + 0.1 * (r % 2), 1.04 + 0.27 * r) for r in range(3) for k in range(4)][:12]
SEATS = [s for i, s in enumerate(SEATS) if i not in (3, 8)]
ORDER = (4, 1, 7, 5, 9, 0, 2, 3, 6, 8)


def enzyme(c, x, y, busy):
    """A round enzyme with a notch on its right; a busy one holds a dot in the notch."""
    r = 0.075
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in
           (math.radians(42 + 276 * i / 30) for i in range(31))]
    c.path([*pts, (x + 0.005, y)], closed=True, width=0.8, fill=tint("ink", 0.72 if busy else 0.93))
    if busy:
        c.point((x + 0.05, y), color="accent", r=1.9)


def moment(c, s, busy, dots, count, seed):
    c.view(0, 1.24, 0, 2.02)
    c.rounded_rect(0.06, 0.9, 1.18, 1.76, 0.08, color=None, fill=tint("water", 0.9))
    c.path([(0.06, 1.98), (0.06, 0.96), (0.08, 0.92), (0.12, 0.9), (1.12, 0.9), (1.16, 0.92), (1.18, 0.96), (1.18, 1.98)],
           width=1.0)
    c.segment((0.06, 1.76), (1.18, 1.76), color="water", width=0.8)
    for k, (x, y) in enumerate(SEATS):
        enzyme(c, x, y, k in ORDER[:count])
    rnd, got = random.Random(seed), []
    while len(got) < dots:
        x, y = rnd.uniform(0.11, 1.13), rnd.uniform(0.95, 1.71)
        if all(math.hypot(x - u, y - v) > 0.105 for u, v in SEATS) and all(math.hypot(x - u, y - v) > 0.052 for u, v in got):
            got.append((x, y))
    for q in got:
        c.point(q, color="accent", r=1.5)
    for y, share, name in ((0.5, s / S0, "substrate"), (0.05, busy, "busy enzyme")):
        c.text((0.06, y + 0.24), "\\strut " + name, pos="right", gap=0)
        if share > 0.004:
            c.path([(0.06, y), (0.06 + 1.12 * share, y), (0.06 + 1.12 * share, y + 0.11), (0.06, y + 0.11)],
                   color=None, closed=True, fill="accent" if name == "substrate" else "muted")
        c.path([(0.06, y), (1.18, y), (1.18, y + 0.11), (0.06, y + 0.11)], closed=True, width=0.6)


@figure("f5-06-enzyme-strip", size=(w(1), 2.36), panels=PANELS, cols=4, alt=ALT)
def strip(*cs):
    path = run(E0, S0, 2, 50, 10, 60, 5e-4)
    want = ((0, 30.0, 0.0, 30, 0, "at the start"), (0.05, 29.9, 0.5, 26, 5, "0.05 seconds"),
            (18, 14.9, 0.33, 12, 3, "18 seconds"), (60, 1.4, 0.05, 1, 0, "60 seconds"))
    for k, (c, (t, s, busy, dots, count, name)) in enumerate(zip(cs, want, strict=True)):
        got = path[int(round(t / 5e-4))]
        assert abs(got[1] - s) < 0.06 and abs(got[2] / E0 - busy) < 0.006
        moment(c, got[1], got[2] / E0, dots, count, 11 + k)
        c.caption = name
