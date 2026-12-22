"""C1, Chapter 6, fig:osmosis-why. Why water moves to the salt. The salt takes up room, so fewer water molecules are free to leave the salty side, and more water crosses to it. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import SOLUTE, WATER, crooked, vbilayer, water

CODE = "C1"


def tank(c, left_level, right_level, solute=True):
    c.polyline([(-3, 6), (-3, 0.4), (3, 0.4), (3, 6)], color="ink", width=1.2)
    vbilayer(c, 0.5, max(left_level, right_level) + 0.1, 0.0, w=0.8)
    c.polygon([(-2.95, 0.42), (-0.45, 0.42), (-0.45, left_level), (-2.95, left_level)],
              fill=tint(WATER, 0.5), color=None)
    c.polygon([(0.45, 0.42), (2.95, 0.42), (2.95, right_level), (0.45, right_level)],
              fill=tint(WATER, 0.65), color=None)
    rng = np.random.default_rng(3)
    for _ in range(10):
        water(c, (rng.uniform(-2.7, -0.7), rng.uniform(0.8, left_level - 0.3)), r=0.2)
    for _ in range(6):
        water(c, (rng.uniform(0.7, 2.7), rng.uniform(0.8, right_level - 0.3)), r=0.2)
    if solute:
        for _ in range(7):
            p = (rng.uniform(0.7, 2.7), rng.uniform(0.8, right_level - 0.3))
            c.circle(p, 0.26, fill=tint(SOLUTE, 0.3), color=SOLUTE)


@figure("c1-06-osmosis-why", size=(4.5, 2.7), panels=2,
        alt="Two panels of a tank split by a vertical membrane. At the start the levels are equal: pure water on the left with many water molecules, salt water on the right with fewer water molecules among the salt. Crooked arrows cross both ways, more to the right. Later the right level has risen above the left by a height h.")
def osmosis_why(start, later):
    # Start: equal levels, water crowds more on the left, so more crosses right.
    tank(start, 4.6, 4.6)
    start.text((-1.7, 5.4), "pure water", pos="center", color=WATER)
    start.text((1.7, 5.4), "salt water", pos="center", color=SOLUTE)
    crooked(start, (-0.6, 3.6), (0.6, 3.6), color=WATER, amp=0.16, waves=2, width=1.4)
    crooked(start, (0.6, 2.4), (-0.6, 2.4), color=WATER, amp=0.16, waves=2, width=0.7)
    start.text((0, 1.0), "more water crosses to the salt", pos="center", color=WATER)
    start.caption = "start"
    # Later: the right level has risen; the height difference h is the key result.
    tank(later, 3.4, 5.4)
    crooked(later, (-0.6, 2.6), (0.6, 2.6), color=WATER, amp=0.16, waves=2, width=1.2)
    later.segment((3.0, 3.4), (3.6, 3.4), color="accent", width=0.8)
    later.segment((3.0, 5.4), (3.6, 5.4), color="accent", width=0.8)
    later.arrow((3.3, 3.4), (3.3, 5.4), color="accent", both=True)
    later.label((3.3, 4.4), "h", pos="right", color="accent")
    later.caption = "later"
