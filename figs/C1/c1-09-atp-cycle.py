"""C1, Chapter 9, fig:atp-cycle (01-the-common-currency.md). The ATP ring: a loop with two arrows. The left side
earns ATP back at a power station, from food or from light; the right side spends it into ADP and a phosphate for the
work of the cell. A schematic, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_09 import ATP, FLOW, atp_token


CODE = "C1"


@figure("c1-09-atp-cycle", size=(4.0, 2.75),
        alt="A ring with two arrows. On the right, ATP breaks into ADP and a phosphate, and the arrow is marked:"
            " work of the cell, such as pumps, motors and building. On the left, ADP and a phosphate join back"
            " into ATP, and the arrow is marked: power station, from food or from light. The ring turns thousands"
            " of times a day.")
def atp_cycle(c):
    inches(c, 4.0, 2.75)
    x, y, r = 1.94, 1.315, 0.92

    def way(a0, a1, color):
        a = np.radians(np.linspace(a0, a1, 60))
        c.path(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), color=color, width=2.0, arrow="->")
    atp_token(c, (x, y + r), 0.25)
    c.rounded_rect(x - 0.4, y - r - 0.18, x + 0.4, y - r + 0.18, 0.12, fill=tint("ink", 0.92), color="ink", width=1.1)
    c.text((x, y - r), "ADP + P", pos="center")
    way(243, 109, FLOW)
    way(71, -62, ATP)
    lines(c, (x - r - 0.06, y), r"power\\station:\\from food\\or light", pos="left", align="right")
    lines(c, (x + r + 0.06, y), r"work of the\\cell: pumps,\\motors,\\building", pos="right", align="left", color=ATP)
    lines(c, (x, y), r"the ring turns\\thousands of\\times a day")
