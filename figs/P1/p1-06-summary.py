"""P1, Chapter 6, fig:p1-06-summary (summary.md). The streams, the thin sheet, the diary."""

import numpy as np

from _p1_06 import BAST, PHLOEM, WOOD, hatch_ring, head, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.55
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def streams(c, x):
    y0, y1 = 0.62, 2.10
    c.polygon([(x - 0.20, y0), (x + 0.20, y0), (x + 0.20, y1), (x - 0.20, y1)], fill=WOOD, color="ink", width=0.8)
    for s in (-1, 1):
        a, b = sorted((x + s * 0.20, x + s * 0.36))
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=PHLOEM, color="ink", width=0.8)
        c.arrow((x + s * 0.28, y1 - 0.10), (x + s * 0.28, y0 + 0.10), color="ink", width=2.8)
    c.arrow((x, y0 + 0.08), (x, y1 - 0.08), color="water", width=1.2)
    say(c, x, 0.40, "water up, pulled")
    say(c, x, 0.18, "sugar out, pushed")


def sheet(c, x):
    y = 1.40
    c.polygon(oval(x, y, 0.68), fill=BAST, color="ink", width=1.0)
    c.polygon(oval(x, y, 0.55), fill="white", color="ink", width=0.7)
    c.polygon(oval(x, y, 0.46), fill=WOOD, color="ink", width=0.7)
    hatch_ring(c, x, y, 0.46, 0.55, n=56, width=0.8, skew=7)
    say(c, x, y, "wood")
    say(c, x, 0.40, "wood on the inside,")
    say(c, x, 0.18, "bark on the outside")


def diary(c, x):
    y0, y1 = 0.80, 1.96
    q = x - 0.68
    c.polygon([(q, y0), (x + 0.68, y0), (x + 0.68, y1), (q, y1)], fill=WOOD, color="ink", width=1.0)
    for d in (0.22, 0.24, 0.10, 0.20, 0.08, 0.09, 0.21, 0.22):
        q += d
        c.polygon([(q - 0.035, y0), (q, y0), (q, y1), (q - 0.035, y1)], fill=tint("ink", 0.30), color=None)
    say(c, x, 0.40, "one ring for each")
    say(c, x, 0.18, "period of growth")


@figure("p1-06-summary", size=(W, H), aspect="equal",
        alt="Three panels. The streams: a stem with a thin arrow up in the wood and thick arrows down in the inner bark. The thin sheet: a cut trunk with a hatched ring between wood and bark. The diary: a piece of wood with wide and narrow "
            "rings, one for each period of growth.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The streams", "The thin sheet", "The diary"), (streams, sheet, diary), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
