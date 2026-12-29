"""B1, Chapter 12, fig:b1-12-diatom-boxes (section 4). (a) Two divisions of a diatom in section. (b) The width of a clone over many divisions."""

import numpy as np

from _b1_12 import CODE, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.62
WA, WB, HP = 3.02, 2.18, 2.30
T = 0.050      # the wall
STEP = 0.112   # what a new half is narrower
WIDE = 0.76
OLD, NEW = tint("ink", 0.62), "accent"


def half(c, x, y, wide, high, up, color):
    """One half of the box as an open tray. up = True: the lid, open below."""
    a, b = wide / 2, wide / 2 - T
    m = 1 if up else -1
    pts = np.array([(-a, 0), (-a, high), (a, high), (a, 0), (b, 0), (b, high - T), (-b, high - T), (-b, 0)])
    c.polygon(pts * [1, m] + (x, y), fill=color, color="ink", width=0.7)


def box(c, x, y, wide, top, low):
    """A box with a lid of the width `wide` and an inner half that is one step narrower."""
    c.polygon([(x - wide / 2 + T, y - 0.19), (x + wide / 2 - T, y - 0.19), (x + wide / 2 - T, y + 0.19), (x - wide / 2 + T, y + 0.19)], fill="white", color=None)
    c.polygon(sh.blob((wide - 2 * T - STEP) / 2 - 0.02, 0.125, 0, n=60, power=3) + (x, y), fill=tint("membrane", 0.60), color=None)
    c.polygon(oval(x, y, 0.05), fill=tint("dna", 0.45), color="ink", width=0.5)
    half(c, x, y - 0.07, wide - 2 * T - 0.012, 0.15, False, low)
    half(c, x, y - 0.06, wide, 0.27, True, top)


@figure("b1-12-diatom-boxes", size=(W, H), aspect="equal", panels=2, cols=2, ratios=(WA, WB),
        alt="Panel a: glass boxes in section. One box with a wide outer half and a narrower inner half gives two daughters. One daughter is as wide as the mother "
            "and the other is narrower. The next row shows four boxes: one of full width, two one step narrower, one two steps narrower. New halves are drawn in "
            "colour. Panel b: a line of size against divisions, which falls step by step from 67 to about 42 micrometres, then jumps to about 104 micrometres after "
            "two cells have joined.")
def boxes(a, b):
    a.view(0, WA, 0, HP)
    ws = [WIDE, WIDE - STEP, WIDE - 2 * STEP]
    gap = (WA - ws[0] - 2 * ws[1] - ws[2] - 0.06) / 3
    x, xs = 0.03, []
    for k in (0, 1, 1, 2):
        xs.append(x + ws[k] / 2)
        x += ws[k] + gap
    y1, y2, y3 = 2.04, 1.33, 0.62
    m1, m2 = (xs[0] + xs[1]) / 2, (xs[2] + xs[3]) / 2
    top = (m1 + m2) / 2
    box(a, top, y1, ws[0], OLD, OLD)
    box(a, m1, y2, ws[0], OLD, NEW)
    box(a, m2, y2, ws[1], OLD, NEW)
    for x, k, (t, l) in zip(xs, (0, 1, 1, 2), ((OLD, NEW),) * 4, strict=True):
        box(a, x, y3, ws[k], t, l)
        say(a, x, 0.27, str(k))
    for p, q in (((top - 0.12, y1 - 0.26), (m1 + 0.12, y2 + 0.27)), ((top + 0.12, y1 - 0.26), (m2 - 0.12, y2 + 0.27)),
                 ((m1 - 0.08, y2 - 0.26), (xs[0] + 0.06, y3 + 0.27)), ((m1 + 0.08, y2 - 0.26), (xs[1] - 0.06, y3 + 0.27)),
                 ((m2 - 0.08, y2 - 0.26), (xs[2] + 0.06, y3 + 0.27)), ((m2 + 0.08, y2 - 0.26), (xs[3] - 0.06, y3 + 0.27))):
        a.arrow(p, q, color="ink", width=1.0)
    say(a, WA / 2, 0.08, "steps narrower")
    a.caption = "two divisions"

    b.view(0, WB, 0, HP)
    f = ph.Frame(b, (0, 30), (0, 125), box=(0.40, 0.34, WB - 0.12, HP - 0.32))
    f.axes(x="", y="", xticks=[], yticks=[0, 42, 67, 104], over=0.08, grid=False)
    say(b, 0.02, HP - 0.10, "width (µm)", pos="right")
    say(b, WB - 0.02, 0.17, "divisions", pos="left")
    xs, ys = [1.0], [67.0]
    for k in range(16):
        xs += [1.0 + (k + 1) * 1.1] * 2
        ys += [ys[-1], ys[-1] - 25 / 16]
    b.path(f.pts(xs, ys), color="ink", width=1.4)
    u = xs[-1]
    b.path(f.pts([u + 0.4, u + 1.4], [44, 102]), color="accent", width=1.4, arrow="->")
    xs, ys = [u + 1.7], [104.0]
    for k in range(7):
        xs += [u + 1.7 + (k + 1) * 1.1] * 2
        ys += [ys[-1], ys[-1] - 25 / 16]
    b.path(f.pts(xs, ys), color="ink", width=1.4)
    p = f.pts([12.0], [100])[0]
    say(b, p[0], p[1] + 0.09, "two cells")
    say(b, p[0], p[1] - 0.09, "join")
    b.caption = "one clone"
