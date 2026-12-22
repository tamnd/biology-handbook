"""C1, Chapter 6, fig:osmosis-u-tube. An osmometer. Water crosses to the sugar arm and its column rises until the weight of the extra height stops the net flow. Even a weak solution pulls hard. A drawing of our own, not to scale: a real column would be about 25 m tall."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import SOLUTE, WATER, crooked, vbilayer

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
    lvl_l, lvl_r = 3.3, 5.3
    # The liquid fills the whole U; the two arms meet through the bottom channel.
    liquid = [(-2.5, lvl_l), (-2.5, 0), (2.5, 0), (2.5, lvl_r),
              (1.5, lvl_r), (1.5, 1.0), (-1.5, 1.0), (-1.5, lvl_l)]
    c.polygon(liquid, fill=tint(WATER, 0.55), color=None)
    # The glass: an inner and an outer U outline.
    c.polyline([(-1.5, 6.2), (-1.5, 1.0), (1.5, 1.0), (1.5, 6.2)], color="ink", width=1.1)
    c.polyline([(-2.5, 6.2), (-2.5, 0.0), (2.5, 0.0), (2.5, 6.2)], color="ink", width=1.1)
    vbilayer(c, 0.05, 0.95, 0.0, w=0.7, rh=0.22)
    c.text((0.0, -0.45), "membrane: passes water, not sugar", pos="below", color="muted")
    # Sugar is only in the right arm.
    rng = np.random.default_rng(5)
    for _ in range(9):
        p = (rng.uniform(1.6, 2.4), rng.uniform(1.3, lvl_r - 0.3))
        c.circle(p, 0.2, fill=tint(SOLUTE, 0.3), color=SOLUTE)
    c.text((-2.0, 6.5), "pure water", pos="above", color=WATER)
    c.text((2.0, 6.5), "sugar water", pos="above", color=SOLUTE)
    crooked(c, (-0.5, 0.5), (0.5, 0.5), color=WATER, amp=0.14, waves=2, width=1.0)
    # The height difference h is the measure: the key, in the accent.
    c.segment((2.5, lvl_l), (3.1, lvl_l), color="accent", width=0.7)
    c.segment((2.5, lvl_r), (3.1, lvl_r), color="accent", width=0.7)
    c.arrow((2.9, lvl_l), (2.9, lvl_r), color="accent", both=True)
    c.label((2.9, (lvl_l + lvl_r) / 2), "h", pos="right", color="accent")
    # The numbers from the law of van't Hoff.
    c.label((-5.2, 4.6), r"\Pi = \rho g h = c\,R\,T", pos="right")
    c.text((-5.2, 3.7), "c = 0.1 mol/L, T = 298 K", pos="right", color="muted")
    c.label((-5.2, 2.9), r"\Pi \approx 2.48\times10^{5}\ \mathrm{Pa} \approx 2.4\ \mathrm{atm}", pos="right")
    c.text((-5.2, 2.0), "about 25 m of water", pos="right", color="muted")
