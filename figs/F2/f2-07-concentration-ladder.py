"""F2, Chapter 7, fig:concentration-ladder. A ladder of concentrations in living things, on a logarithmic scale.

The values are illustrative order-of-magnitude marks. The hydrogen ion in pure water is 1e-7 mol/L. A blood glucose
report near 5 mmol/L is a worked value, not a population norm. The sodium of the WHO oral rehydration solution is
near 75 mmol/L (whoors2006). Physiological saline is 0.154 mol/L and seawater holds about 0.6 mol/L of dissolved
salts (flowers2019). The plate shows that life works across many powers of ten of concentration. The five points are
numbered on the axis and named in the key below, so no label crowds another.
"""

import math

from _f2_07 import CODE, w
from bhb.figlib import figure, tint

MARKS = [
    ("1", 1e-7, 0.3, "$\\mathrm{H^+}$ in pure water"),
    ("2", 5e-3, 0.3, "blood glucose, about 5 mmol/L"),
    ("3", 0.075, 0.3, "sodium of the ORS drink, 75 mmol/L"),
    ("4", 0.154, 0.52, "physiological saline, 0.154 mol/L"),
    ("5", 0.6, 0.3, "salt of seawater, about 0.6 mol/L"),
]


def X(conc):
    """Inches along the axis for a concentration in mol/L."""
    return 0.58 * (math.log10(conc) + 7)


def mark(c, p, num):
    c.circle(p, 0.095, fill=tint("accent", 0.75), color="ink", width=0.8)
    c.text(p, num)


@figure("f2-07-concentration-ladder", size=(w(0.9), 2.4),
        alt="A horizontal axis of concentration on a logarithmic scale, in moles per litre, with a tick at each"
            " power of ten from ten to the minus seven on the left to one on the right. Five numbered points sit on"
            " the axis: point 1, the hydrogen ion in pure water, at ten to the minus seven; point 2, blood glucose,"
            " at about 5 millimoles per litre; point 3, the sodium of the oral rehydration drink, at 75 millimoles"
            " per litre; point 4, physiological saline, at 0.154 moles per litre; point 5, the salt of seawater, at"
            " about 0.6 moles per litre. A key below names the five points. Life works across many powers of ten.")
def concentration_ladder(c):
    c.segment((-0.2, 0), (X(2), 0), width=1.0)
    for k in range(-7, 1):
        c.tick((X(10 ** k), 0), direction=(0, 1), length=4.0)
        c.text((X(10 ** k), -0.05), f"$10^{{{k}}}$", pos="below", gap=1)
    c.text((X(10 ** -3.5), -0.26), "concentration (mol/L)", pos="below", gap=1)
    for i, (num, conc, high, name) in enumerate(MARKS):
        c.segment((X(conc), 0), (X(conc), high), color="muted", width=0.8)
        mark(c, (X(conc), high), num)
        mark(c, (0.65, -0.7 - 0.23 * i), num)
        c.text((0.8, -0.7 - 0.23 * i), name, pos="right")
