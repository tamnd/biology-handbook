"""A2, Chapter 7, fig:a2-07-canal-strip (04-balance-without-looking.md). One canal from above at rest, at the start of a turn, in an even turn and after the stop. The ring turns clockwise: at the bottom its wall moves to the left, so fluid that stays behind pushes the flap to the right."""

import numpy as np

from _a2_07 import arc, head, lead, ring, say, strokes, w
from bhb.figlib import figure

W, H = w(1), 2.45
PANELS = 4
SHOW = [("Rest", 0.0, False, False, 7), ("Start", 0.62, True, False, 16), ("Steady turn", 0.0, True, True, 7), ("Stop", -0.62, False, True, 3)]


@figure("a2-07-canal-strip", size=(W, H), aspect="equal",
        alt="Four panels. Each shows a ring with fluid seen from above and a flap at the bottom, and below it a line of impulses. Rest: no arrows, the flap is "
            "upright, strokes at a middle spacing. Start: an outer arrow shows the ring turning clockwise, the flap bends to the right, the strokes are dense. "
            "Steady turn: an outer arrow and an equal inner arrow, the flap is upright, the strokes have a middle spacing. Stop: only the inner arrow is left, the "
            "flap bends to the left, the strokes are few.")
def canal_strip(c):
    c.view(0, W, 0, H)
    q = (W - 0.04 - 0.24) / 4
    for k, (name, lean, turn, flow, n) in enumerate(SHOW):
        x0 = 0.02 + k * (q + 0.08)
        x, y = x0 + q / 2, 1.30
        c.rounded_rect(x0, 0.02, x0 + q, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, x, H - 0.16, name)
        ring(c, x, y, 0.40, lean, thick=0.19)
        if turn:
            p = arc(x, y, 0.60, 132, 58, 30)
            c.path(p[:-3], color="ink", width=2.0)
            c.arrow(tuple(p[-5]), tuple(p[-1]), color="ink", width=2.0)
        if flow:
            p = arc(x, y, 0.40, 132, 58, 30)
            c.path(p[:-3], color="accent", width=2.0)
            c.arrow(tuple(p[-6]), tuple(p[-1]), color="accent", width=2.0)
        if k == 0:
            say(c, x, y + 0.02, "flap")
            lead(c, (x, y - 0.09), (x, y - 0.33))
        c.segment((x0 + 0.10, 0.34), (x0 + q - 0.10, 0.34), color="ink", width=0.7)
        strokes(c, x0 + 0.10 + (q - 0.20) * (np.arange(n) + 0.5) / n, 0.34, 0.22)
        say(c, x, 0.17, ("middle", "many", "middle", "few")[k])
