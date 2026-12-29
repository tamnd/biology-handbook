"""A2, Chapter 11, fig:a2-11-two-accounts (Section 1). The fluid of one day in two accounts, as bands to one scale: 0.024 inch for one litre."""

import numpy as np

from _a2_11 import BLOOD, GLAND, LYMPH, PALE, head, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.36
K = 0.024
X0, X1 = 0.92, 4.40          # the right edge of the capillary, the left edge of the vein
FLOW = tint("water", 0.55)


def band(c, pts, litres, fill):
    p = sh.spline(pts, 14)
    n = sh.normals(p) * litres * K / 2
    c.polygon(np.vstack([p + n, (p - n)[::-1]]), fill=fill, color="ink", width=0.7)


def ends(c, y0, y1):
    for x0, x1, words, x in ((0.62, X0, "blood", 0.30), (X1, X1 + 0.30, "vein", 5.10)):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=BLOOD, color="ink", width=0.9)
        say(c, x, (y0 + y1) / 2, words)


@figure("a2-11-two-accounts", size=(W, H), panels=2, cols=1, aspect="equal",
        alt="Two panels with bands from left to right, drawn to one scale. Panel a, the older account: a band of 24 litres leaves the blood; 20.4 litres turn back into the blood at once, and 3.6 litres go on "
            "as lymph to the veins. Panel b, the newer account: a band of 8 litres leaves the blood, and all of it becomes lymph; 4 litres go back into the blood in the lymph nodes, and 4 litres go on to the veins.")
def accounts(a, b):
    for c in (a, b):
        c.view(0, W, 0, 1.38)
    a.caption, b.caption = "the older account", "the newer account"
    # a: 24 out, 20.4 back, 3.6 on. The top edge of the band of 24 is at 1.34.
    ends(a, 0.0, 1.38)
    top, big, on = 1.34, 24 * K, 3.6 * K
    turn = big - on
    gap = 0.045                           # half the space between the way out and the way back
    ym = top - big - gap                  # the axis of the turn
    xt = 1.95
    q = np.linspace(np.pi / 2, -np.pi / 2, 40)
    outer = [(xt + (turn + gap) * np.cos(k), ym + (turn + gap) * np.sin(k)) for k in q]
    inner = [(xt + gap * np.cos(k), ym + gap * np.sin(k)) for k in q[::-1]]
    a.polygon([(X0, top), (X1, top), (X1, top - on), (xt, top - on), (X0, top - on)], fill=LYMPH, color=None)
    a.polygon([(X0, top)] + [(1.75, top), (xt, top - on)] + outer + [(X0, ym - gap - turn), (X0, ym - gap)] + inner + [(X0, ym + gap)], fill=FLOW, color=None)
    a.path([(X0, top), (X1, top)], color="ink", width=0.8)
    a.path([(X1, top - on)] + outer + [(X0, ym - gap - turn)], color="ink", width=0.8)
    a.path([(X0, ym - gap)] + inner + [(X0, ym + gap)], color="ink", width=0.8)
    say(a, 1.36, top - big / 2, "24 L out")
    a.arrow((1.72, top - big / 2), (1.98, top - big / 2), width=1.4)
    say(a, 1.52, ym - gap - turn / 2, "20.4 L back")
    a.arrow((1.10, ym - gap - turn / 2), (0.96, ym - gap - turn / 2), width=1.4)
    say(a, 3.40, top - on - 0.14, "3.6 L as lymph")
    a.arrow((4.20, top - on / 2), (4.37, top - on / 2), width=1.4)
    # b: 8 out, 4 back in the nodes, 4 on
    ends(b, 0.0, 1.38)
    y = 0.86
    q = 2 * K
    b.path([(X0, y), (X1, y)], color=None)
    band(b, [(X0, y), (1.7, y), (2.74, y)], 8, LYMPH)
    band(b, [(2.70, y + q), (3.4, y + q), (X1, y + q)], 4, LYMPH)
    band(b, [(2.70, y - q), (2.95, y - q), (3.02, y - q - 0.12), (3.02, 0.42), (3.02, 0.27)], 4, FLOW)
    b.polygon(sh.place(sh.blob(0.34, 0.27, rough=0, n=60), (2.86, y)), fill=GLAND, color="ink", width=1.0)
    b.polygon([(2.74, 0.10), (3.30, 0.10), (3.30, 0.27), (2.74, 0.27)], fill=BLOOD, color="ink", width=0.9)
    b.arrow((3.02, 0.50), (3.02, 0.30), width=1.4)
    b.arrow((4.20, y + q), (4.36, y + q), width=1.4)
    say(b, 1.62, y + 0.21, "8 L out, all lymph")
    say(b, 2.86, y + 0.38, "nodes")
    say(b, 3.80, y + 0.22, "4 L on")
    say(b, 3.12, 0.44, "4 L back", pos="right")
    say(b, 2.68, 0.185, "blood", pos="left")
