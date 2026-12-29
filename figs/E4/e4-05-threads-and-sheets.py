"""E4, Chapter 5, fig:e4-05-threads-and-sheets. Three large fossils in our own outlines, from sizes in the papers.
(a) Qingshania, Chuanlinggou Formation, north China: threads 20 to 194 micrometres wide, mean 73, one row of barrel-shaped cells,
a round body in some cells (miao2024b). (b) Grypania, Montana: a coiled ribbon about 2 millimetres wide, 24 across (knoll2006).
(c) the largest tongue of the Gaoyuzhuang rocks, north China, 28.6 by 7.6 centimetres (zhu2016). The hand is 18 cm long."""

import math

import numpy as np

from _e4_05 import THREAD, bar, barrels, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55


def hand(c, x, y, k):
    """The outline of a hand that points to the right. k is the length in inches of 1 centimetre, the hand 18 cm long."""
    p = [(0, -2.6), (3.0, -3.2), (7.5, -4.2), (9.0, -4.3), (13.6, -4.6), (14.4, -4.0), (13.6, -3.3), (9.8, -2.6), (10.0, -2.2), (16.4, -2.3),
         (17.1, -1.5), (16.4, -0.8), (10.2, -0.5), (10.2, -0.1), (17.2, 0.4), (18.0, 1.2), (17.2, 1.9), (10.1, 1.6), (10.0, 2.0),
         (15.4, 3.1), (16.0, 3.9), (15.2, 4.5), (9.2, 3.9), (7.0, 4.1), (9.0, 5.8), (9.4, 6.9), (8.4, 7.1), (4.8, 5.4), (2.6, 3.4), (0, 2.6)]
    c.spline([(x + k * a, y + k * b) for a, b in p], color="muted", width=0.9, closed=False)


@figure("e4-05-threads-and-sheets", size=(W, H), aspect="equal",
        alt="Panel a: a thread of eleven barrel-shaped cells, broken at both ends, one with a round body. Panel b: a ribbon coiled to "
            "a disc 24 millimetres across. Panel c: a tongue-shaped sheet 28.6 centimetres long beside the outline of a hand.")
def threads_and_sheets(c):
    c.view(0, W, 0, H)
    k = 1 / 150
    barrels(c, 0.42, 3.08, 73 * k / 2, [n * k for n in (62, 50, 58, 70, 46, 64, 74, 52, 40, 66, 56)], spore=6)
    c.text((0.05, 3.42), r"\textbf{(a)}", pos="right")
    bar(c, 4.36, 2.64, 100 * k, r"100 \textmu m")
    c.text((0.42, 2.68), "one row of cells, broken at both ends", pos="right")
    # (b) a flat spiral: width of the ribbon 2 mm, outer radius 12 mm
    s = 1.22 / 24
    x, y, turns = 0.80, 1.42, 3.1
    r0, r1 = 12 * s - 1.0 * s, 2.6 * s
    t = np.linspace(0, turns * 2 * math.pi, 150)
    r = r0 - (r0 - r1) * t / t[-1]
    mid = [(x + a * math.cos(b), y + a * math.sin(b)) for a, b in zip(r, t)]
    out = [(x + (a + s) * math.cos(b), y + (a + s) * math.sin(b)) for a, b in zip(r, t)]
    inn = [(x + (a - s) * math.cos(b), y + (a - s) * math.sin(b)) for a, b in zip(r, t)]
    c.polygon(out + inn[::-1], fill=tint("muted", 0.55), color="muted", width=0.8)
    c.text((0.05, 2.32), r"\textbf{(b)}", pos="right")
    bar(c, x - 5 * s, 0.38, 10 * s, "10 mm")
    # (c) the tongue, 10 cm to the inch
    q = 0.1
    x0, y0 = 1.98, 1.85
    top = [(0, 0.10), (0.15, 2.0), (1.2, 3.1), (6, 3.6), (14, 3.8), (21, 3.7), (25.5, 3.0), (28.0, 1.4), (28.6, 0)]
    low = [(28.1, -1.5), (25.5, -3.1), (21, -3.8), (14, -3.8), (6, -3.5), (1.2, -3.0), (0.15, -1.9)]
    c.polygon([(x0 + q * a, y0 + q * b) for a, b in top + low], fill=tint(THREAD, 0.60), color=THREAD, width=1.0)
    for b in (-2.4, -1.2, 0.0, 1.2, 2.4):
        c.path([(x0 + q * a, y0 + q * b * f) for a, f in ((1.2, 0.95), (6, 1), (14, 1.05), (21, 1.0), (25.4, 0.78))], color=THREAD, width=0.5)
    hand(c, 2.05, 0.68, q)
    c.text((1.66, 2.32), r"\textbf{(c)}", pos="right")
    c.text((4.00, 1.02), "a hand", pos="right")
    bar(c, 3.98, 0.38, 10 * q, "10 cm")
