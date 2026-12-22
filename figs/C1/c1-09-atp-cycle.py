"""C1, Chapter 9, fig:atp-cycle (01-the-common-currency.md). The ATP ring: a loop with two arrows. The left side
earns ATP back at a power station, from food or from light; the right side spends it into ADP and a phosphate for the
work of the cell. A schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP, FLOW

CODE = "C1"


def _arc(c, a0, a1, color, width):
    a = np.radians(np.linspace(a0, a1, 60))
    c.path(np.stack([1.25 * np.cos(a), 1.25 * np.sin(a)], axis=1), color=color, width=width, arrow="->")


@figure("c1-09-atp-cycle", size=(4.0, 2.9),
        alt="A ring with two arrows. On the left, ADP and a phosphate join back into ATP, and the arrow is marked: "
            "power station, from food or from light. On the right, ATP breaks into ADP and a phosphate, and the arrow "
            "is marked: work of the cell, such as pumps, motors and building. The ring turns many thousands of times a "
            "day.")
def atp_cycle(c):
    top, bot = (0.0, 1.25), (0.0, -1.25)
    c.circle(top, 0.44, fill=tint(ATP, 0.3), color=ATP, width=1.5)
    c.text(top, "ATP", pos="center", color=ATP)
    c.circle(bot, 0.46, fill=tint("muted", 0.85), color="ink", width=1.2)
    c.text(bot, "ADP + P", pos="center")
    # left side: ADP + P climbs back up to ATP (power station)
    _arc(c, 248, 112, FLOW, 2.0)
    # right side: ATP drops down to ADP + P (work of the cell)
    _arc(c, 70, -68, ATP, 2.2)
    c.text((-1.4, 0.2), "power station:", pos="left", color=FLOW)
    c.text((-1.4, -0.08), "from food or light", pos="left", color=FLOW)
    c.text((1.4, 0.2), "work of the cell:", pos="right", color=ATP)
    c.text((1.4, -0.08), "pumps, motors, building", pos="right", color=ATP)
    c.text((0.0, 0.2), "the ring turns", pos="center")
    c.text((0.0, -0.02), "many thousands", pos="center")
    c.text((0.0, -0.24), "of times a day", pos="center")
