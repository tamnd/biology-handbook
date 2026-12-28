"""C1, Chapter 6, fig:osmosis-why. Why water moves to the salt. The salt takes up room, so fewer water molecules are free to leave the salty side, and more water crosses to it. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint
from _c1_06 import SOLUTE, WATER, crooked, membrane, soft, water


CODE = "C1"


def tank(c, left_level, right_level, seed):
    """A tank in inches, cut in two by a thin wall with narrow gaps, which let water through and stop the salt."""
    c.view(0, 2.1, 0, 2.45)
    x0, x1, mid, floor = 0.02, 1.76, 0.89, 0.34
    c.polygon([(x0, floor), (mid, floor), (mid, left_level), (x0, left_level)], fill=tint(WATER, 0.72), color=None)
    c.polygon([(mid, floor), (x1, floor), (x1, right_level), (mid, right_level)], fill=tint(WATER, 0.72), color=None)
    c.polyline([(x0, 2.1), (x0, floor), (x1, floor), (x1, 2.1)], color="ink", width=1.2)
    for k in range(8):
        y = floor + 0.02 + 0.215 * k
        c.polygon(soft([(mid - 0.045, y), (mid + 0.045, y), (mid + 0.045, y + 0.15), (mid - 0.045, y + 0.15)], 0.03),
                  fill=tint("membrane", 0.45), color="membrane")
    rng = np.random.default_rng(seed)

    def spread(a, b, level, rows, cols):
        dx, dy = (b - a) / cols, (level - floor) / rows
        return [(a + (i + 0.5 + rng.uniform(-0.16, 0.16)) * dx, floor + (j + 0.5 + rng.uniform(-0.16, 0.16)) * dy)
                for j in range(rows) for i in range(cols)]
    for p in spread(x0 + 0.02, mid - 0.14, left_level - 0.02, round((left_level - floor) / 0.18), 4):
        water(c, p, r=0.045)
    cells = spread(mid + 0.14, x1 - 0.02, right_level - 0.02, round((right_level - floor) / 0.21), 3)
    for k, p in enumerate(cells):
        if k % 3 == (k // 3) % 3:
            c.circle(p, 0.075, fill=tint(SOLUTE, 0.3), color=SOLUTE)
        else:
            water(c, p, r=0.045)


def gap(k):
    """The height of the middle of a gap in the wall."""
    return 0.34 + 0.02 + 0.215 * k - 0.032


@figure("c1-06-osmosis-why", size=(4.5, 2.9), panels=2,
        alt="A tank split by a vertical membrane drawn as a row of narrow gaps. On the left, pure water, drawn as"
            " many small water molecules. On the right, salt water, with fewer water molecules because large salt"
            " ions take up room. Thin crooked arrows show water crossing both ways, more from left to right. The"
            " salt ions stay on the right. Later the level on the right has risen, and the difference in height is"
            " marked h.")
def osmosis_why(start, later):
    # Start: equal levels. Water crosses both ways, more of it to the right.
    tank(start, 1.6, 1.6, 3)
    start.text((0.45, 2.15), "pure water", pos="above", gap=0, color=WATER)
    start.text((1.33, 2.15), "salt water", pos="above", gap=0, color=SOLUTE)
    for k in (2, 5):
        crooked(start, (0.72, gap(k)), (1.08, gap(k)), color=WATER, amp=0.025, waves=3, width=1.7)
    crooked(start, (1.06, gap(3)), (0.73, gap(3)), color=WATER, amp=0.02, waves=3, width=0.7)
    start.text((0.89, 0.22), "more water crosses to the salt", pos="below", gap=0, color=WATER)
    start.caption = "start"
    # Later: the right level has risen. The height difference h is the key result.
    tank(later, 1.18, 2.0, 4)
    for k in (2,):
        crooked(later, (0.72, gap(k)), (1.08, gap(k)), color=WATER, amp=0.025, waves=3, width=1.2)
    crooked(later, (1.06, gap(3)), (0.73, gap(3)), color=WATER, amp=0.025, waves=3, width=1.2)
    later.segment((1.78, 1.18), (1.96, 1.18), color="accent", width=0.8)
    later.segment((1.78, 2.0), (1.96, 2.0), color="accent", width=0.8)
    later.arrow((1.88, 1.18), (1.88, 2.0), color="accent", both=True)
    later.label((1.9, 1.59), "h", pos="right", color="accent")
    later.caption = "later"
