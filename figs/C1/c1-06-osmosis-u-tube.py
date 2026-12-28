"""C1, Chapter 6, fig:osmosis-u-tube. An osmometer. Water crosses to the sugar arm and its column rises until the weight of the extra height stops the net flow. Even a weak solution pulls hard. A drawing of our own, not to scale: a real column would be about 25 m tall."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_06 import SOLUTE, WATER, crooked, membrane, soft, sugar, water


CODE = "C1"

# The law of van't Hoff at the worked numbers: a 0.1 mol/L solution at 298 K.
C = 100.0        # 0.1 mol/L is 100 mol/m^3
R = 8.314        # J/(mol K), the molar gas constant
T = 298.0        # K
PI = C * R * T   # osmotic pressure in Pa
assert round(PI) == 247757, PI
assert round(PI / 1e5, 2) == 2.48
assert round(PI / 101325, 1) == 2.4          # about 2.4 atmospheres
assert round(PI / (1000 * 9.81)) == 25       # a column of water about 25 m tall


@figure("c1-06-osmosis-u-tube", size=(4.24, 3.0),
        alt="A U-tube with a vertical membrane across the bottom bend. The left arm holds pure water at a lower level; the right arm holds sugar water that has risen. A double arrow on the right marks the height difference h. Labels give the osmotic pressure from the law of van't Hoff.")
def osmosis_u_tube(c):
    inches(c, 4.24, 3.0)
    low, high = 1.42, 2.12                     # the two levels
    a, b, d, e = 2.12, 2.52, 3.12, 3.52        # the glass walls, left to right
    y0, y1 = 0.36, 0.72                        # the bottom channel
    c.polygon([(a, low), (a, y0), (e, y0), (e, high), (d, high), (d, y1), (b, y1), (b, low)], fill=tint(WATER, 0.6), color=None)
    c.polyline([(b, 2.44), (b, y1), (d, y1), (d, 2.44)], color="ink", width=1.1)
    c.polyline([(a, 2.44), (a, y0), (e, y0), (e, 2.44)], color="ink", width=1.1)
    mid = (b + d) / 2
    for k in range(3):
        y = y0 + 0.015 + 0.12 * k
        c.polygon(soft([(mid - 0.045, y), (mid + 0.045, y), (mid + 0.045, y + 0.09), (mid - 0.045, y + 0.09)], 0.03),
                  fill=tint("membrane", 0.45), color="membrane")
    c.text((mid, 0.24), "membrane: passes water, not salt", pos="below", gap=0, color="muted")
    # The salt is only on the right of the membrane.
    for p in ((3.24, 1.98), (3.4, 1.78), (3.22, 1.62), (3.39, 1.42), (3.24, 1.2), (3.4, 1.02), (3.22, 0.84), (3.38, 0.6),
              (3.1, 0.5)):
        c.circle(p, 0.055, fill=tint(SOLUTE, 0.3), color=SOLUTE)
    lines(c, ((a + b) / 2, 2.52), "pure water", pos="above", color=WATER)
    lines(c, ((d + e) / 2, 2.52), "salt water", pos="above", color=SOLUTE)
    crooked(c, (mid - 0.2, y0 + 0.12), (mid + 0.2, y0 + 0.12), color=WATER, amp=0.025, waves=3, width=1.2)
    crooked(c, (mid - 0.2, y0 + 0.24), (mid + 0.2, y0 + 0.24), color=WATER, amp=0.025, waves=3, width=1.2)
    # The height difference h is the measure: the key, in the accent.
    c.segment((b + 0.03, low), (d - 0.03, low), color="accent", width=0.7, dash="dashed")
    c.segment((e + 0.03, low), (e + 0.3, low), color="accent", width=0.7)
    c.segment((e + 0.03, high), (e + 0.3, high), color="accent", width=0.7)
    c.arrow((e + 0.2, low), (e + 0.2, high), color="accent", both=True)
    c.label((e + 0.22, (low + high) / 2), "h", pos="right", color="accent")
    # The numbers from the law of van't Hoff.
    c.label((0, 2.12), r"\Pi = \rho g h = c\,R\,T", pos="right", gap=0)
    c.text((0, 1.82), "$c = 0.1$ mol/L, $T = 298$ K", pos="right", gap=0, color="muted")
    c.label((0, 1.42), r"\Pi \approx 2.48\times10^{5}\ \mathrm{Pa}", pos="right", gap=0)
    c.label((0.13, 1.18), r"\approx 2.4\ \mathrm{atm}", pos="right", gap=0)
    c.text((0, 0.88), "about 25 m of water", pos="right", gap=0, color="muted")
