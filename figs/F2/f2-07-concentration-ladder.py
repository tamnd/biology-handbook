"""F2, Chapter 7, fig:concentration-ladder. A ladder of concentrations in living things, on a logarithmic scale.

The values are illustrative order-of-magnitude marks. The hydrogen ion in pure water is 1e-7 mol/L. A blood glucose
report near 5 mmol/L is a worked value, not a population norm. The sodium of the WHO oral rehydration solution is
near 75 mmol/L (whoors2006). Physiological saline is 0.154 mol/L and seawater holds about 0.6 mol/L of dissolved
salts (flowers2019). The plate shows that life works across many powers of ten of concentration. The five points are
numbered on the axis and named in the key below, so no label crowds another.
"""

import math

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

LO, HI = -7.6, 0.6                      # the range of log10(concentration in mol/L)
SCALE = 7.6 / (HI - LO)

MARKS = [
    ("1", 1e-7, "$\\mathrm{H^+}$ in pure water"),
    ("2", 5e-3, "blood glucose, about 5 mmol/L"),
    ("3", 0.075, "sodium of the ORS drink, 75 mmol/L"),
    ("4", 0.154, "physiological saline, 0.154 mol/L"),
    ("5", 0.6, "salt of seawater, about 0.6 mol/L"),
]


def X(conc):
    return (math.log10(conc) - LO) * SCALE


@figure("f2-07-concentration-ladder", size=(w(0.9), 2.6),
        alt="A horizontal axis of concentration on a logarithmic scale, in moles per litre, with a tick at each"
            " power of ten from ten to the minus seven on the left to one on the right. Five numbered points sit on"
            " the axis: point 1, the hydrogen ion in pure water, at ten to the minus seven; point 2, blood glucose,"
            " at about 5 millimoles per litre; point 3, the sodium of the oral rehydration drink, at 75 millimoles"
            " per litre; point 4, physiological saline, at 0.154 moles per litre; point 5, the salt of seawater, at"
            " about 0.6 moles per litre. A key below names the five points. Life works across many powers of ten.")
def concentration_ladder(c):
    x0, x1 = X(10 ** LO), X(10 ** HI)
    c.segment((x0, 0), (x1, 0), color="ink", width=1.0)
    for p in range(-7, 1):
        x = (p - LO) * SCALE
        c.tick((x, 0), direction=(0, 1), length=4.0)
        c.text((x, -0.42), f"$10^{{{p}}}$", pos="center", size="footnotesize")
    c.text((x1 / 2, -1.0), "concentration (mol/L)", pos="center", size="footnotesize")

    for num, conc, _ in MARKS:
        x = X(conc)
        c.circle((x, 0.42), 0.17, fill=tint("accent", 0.35), color="ink", width=0.8)
        c.text((x, 0.42), num, pos="center", size="footnotesize")
        c.segment((x, 0.25), (x, 0.05), color="muted", width=0.7)

    # the key, two rows below the axis
    ky = -1.9
    for i, (num, _, name) in enumerate(MARKS):
        col = i % 2
        row = i // 2
        kx = col * 4.3
        y = ky - row * 0.55
        c.circle((kx, y), 0.17, fill=tint("accent", 0.35), color="ink", width=0.8)
        c.text((kx, y), num, pos="center", size="footnotesize")
        c.text((kx + 0.35, y), name, pos="right", size="footnotesize")
