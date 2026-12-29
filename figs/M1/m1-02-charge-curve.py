"""M1, Chapter 2, fig:m1-02-charge-curve. The mean net charge of ADHK against pH."""

import numpy as np
from _m1_02 import CODE, adhk, inch, lines, say  # noqa: F401
from bhb.figlib import figure


@figure("m1-02-charge-curve",
    size=(5.3, 3.1),
    alt="A graph of net charge from minus 3 to plus 4 against pH from 0 to 14 for the peptide A D H K. The curve "
    "starts near plus 3 and falls in steps near 3.7, 6.5, 8.0 and 10.4, which dashed lines mark, to minus 2. A "
    "dot marks the crossing of the zero line at pH 7.25, the isoelectric point.")
def draw_charge_curve(c):
    inch(c)
    u, v = 0.33, 0.33
    c.arrow((0, -3 * v), (0, 4.1 * v), width=0.9)
    c.arrow((0, -3 * v), (14.5 * u, -3 * v), width=0.9)
    for q in range(-3, 4):
        c.segment((-0.04, q * v), (0, q * v), width=0.8)
        c.label((-0.04, q * v), f"+{q}" if q > 0 else str(q), pos="left")
    for p in range(0, 15, 2):
        c.segment((p * u, -3 * v - 0.04), (p * u, -3 * v), width=0.8)
        c.label((p * u, -3 * v - 0.04), str(p), pos="below")
    c.segment((0, 0), (14.2 * u, 0), color="muted", width=0.8)
    for pka, name in ((3.7, "C end, D"), (6.5, "H"), (8.0, "N end"), (10.4, "K")):
        c.segment((pka * u, -3 * v), (pka * u, 3.55 * v), color="muted", dash="dashed", width=0.8)
        say(c, (pka * u, 3.55 * v), str(pka), pos="above", gap=2)
        say(c, (pka * u, 3.55 * v + (0.16 if "," in name else 0.17)), name, pos="above", gap=2)
    ph = np.linspace(0, 14, 400)
    c.path(np.stack([ph * u, np.array([adhk(p) for p in ph]) * v], axis=1), color="series1", width=1.8)
    assert abs(adhk(7.25)) < 0.005
    c.point((7.25 * u, 0), r=3)
    say(c, (8.15 * u, 0.62 * v), "pI 7.25", pos="right", gap=0)
    say(c, (0.1, 4.0 * v), "net charge", pos="right", gap=0)
    say(c, (14.5 * u, -3 * v + 0.05), "pH", pos="above", gap=0)
