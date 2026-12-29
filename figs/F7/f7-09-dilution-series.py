"""F7, Chapter 9, fig:f7-09-dilution-series. Simulated light of five tubes, and the line of their quantification cycles."""

import math

import numpy as np
from _f7_09 import CODE, crossing, frame, inch, light, say  # noqa: F401
from bhb.figlib import figure

H, LEVEL, TOP = 2.2, 0.05, 6.10e11
STARTS = (6, 5, 4, 3, 2)


@figure(
    "f7-09-dilution-series",
    size=(5.33, 2.95),
    alt=(
        "Panel a: light against cycle from 0 to 40 for five tubes with a million, 100,000, 10,000, 1,000 and 100 molecules. "
        "Five S-shaped curves of the same shape follow each other at equal distances and end at nearly the same height. A "
        "dashed threshold crosses them low down at 14.9, 18.3, 21.6, 24.9 and 28.2. Panel b: quantification cycle against "
        "the number of molecules on a tenfold scale. Five points lie on a falling line with slope minus 3.32, and a second, "
        "dashed line for p equal to 0.9 falls faster, with slope minus 3.59."
    ))
def series(c):
    inch(c)
    rng = np.random.default_rng(3)
    a = frame(c, 0, 0, 3.0, H, (0, 40), (0, 1.12), (0, 10, 20, 30, 40), ())
    b = frame(c, 3.75, 0, 1.45, H, (1.5, 6.5), (10, 34), (2, 4, 6), (10, 15, 20, 25, 30), xform=lambda v: f"10^{{{v}}}")
    found = []
    for e in STARTS:
        y = light(10 ** e, 1.0, TOP)
        found.append(crossing(y, LEVEL))
        seen = np.maximum(y * rng.normal(1.0, 0.012) + rng.normal(0.012, 0.003, len(y)), 0.002)
        c.spline([a(k, v) for k, v in enumerate(seen)], color="series1", width=1.2)
        c.point(a(found[-1], LEVEL + 0.012), color="series1", r=2.0)
        c.point(b(e, found[-1]), color="series1", r=2.4)
    print("Cq", [round(v, 2) for v in found])
    c.segment(a(0, LEVEL + 0.012), a(40, LEVEL + 0.012), width=1.0, dash="dashed")
    k1, k9 = 1 / math.log10(2), 1 / math.log10(1.9)
    total = found[0] / k1 + 6  # the logarithm of the molecules at the threshold
    c.segment(b(1.7, (total - 1.7) * k1), b(6.4, (total - 6.4) * k1), color="series1", width=1.1)
    c.segment(b(1.7, (total - 1.7) * k9), b(6.4, (total - 6.4) * k9), color="series2", width=1.1, dash="dashed")
    say(c, 0.08, 0.27, "threshold", pos="right", gap=0)
    c.text(a(18.0, 0.62), "$10^6$", pos="left", color="series1")
    c.text(a(33.6, 0.62), "$10^2$", pos="right", color="series1")
    c.text(b(3.1, 21.0), "$p = 1$", pos="left", color="series1")
    c.text(b(4.2, 26.5), "$p = 0.9$", pos="right", color="series2")
    say(c, 1.5, -0.36, "cycle")
    say(c, 4.47, -0.36, "molecules")
    say(c, -0.02, H + 0.18, "(a) light", pos="right", gap=0)
    c.text((3.42, H + 0.18), r"\strut (b) $C_q$", pos="right", gap=0)
