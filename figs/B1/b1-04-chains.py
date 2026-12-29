"""B1, Chapter 4, fig:b1-04-chains (section 5). Dye flows back into a dark cell of a chain, and a cable of cells leads electrons."""

import numpy as np

from _b1_04 import CODE, GREEN, GREY, WATER, curve, dots, heterocyst, lead, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
A = 1.28
B = 2.62


@figure("b1-04-chains", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels. Panel a: a thread of beads, nine green cells and one larger pale heterocyst. One green cell is dark after the laser, and arrows bring "
            "dye from its two neighbours. Panel b: two upright threads from dark mud up into water with oxygen. The left one is whole, and an arrow for "
            "electrons runs from sulfide at the bottom to oxygen at the top. The right one has a gap, and dots for electrons crowd below the gap.")
def chains(a, b):
    for c in (a, b):
        c.view(-A, A, 0, B)
    # (a) ten beads on a gentle arc
    n = 10
    x = np.linspace(-1.12, 1.12, n)
    y = 1.30 + 0.10 * np.sin(1.6 * x)
    for k in range(n):
        if k == 7:
            heterocyst(a, x[k], y[k], 0.155, 0.17)
            say(a, x[k], y[k], "H")
        else:
            a.circle((x[k], y[k]), 0.122, fill=GREY if k == 3 else GREEN, color="ink", width=0.9)
    for s in (1, -1):
        q = curve([(x[3 + s], y[3 + s] + 0.15), (x[3] + s * 0.15, y[3] + 0.30), (x[3] + s * 0.03, y[3] + 0.17)], 40)
        a.path(q[:-6], color="accent", width=1.4)
        a.arrow(q[-9], q[-1], color="accent", width=1.4)
    say(a, x[3], y[3] + 0.36, "glowing dye", pos="above", gap=0.5)
    lead(a, (x[3], y[3] - 0.13), (x[3], 0.88))
    say(a, x[3], 0.89, "dark after the laser", pos="below", gap=0.5)
    a.caption = "a chain that shares"
    # (b) two cables
    top, foot = 1.78, 0.62
    b.polygon([(-A, top), (A, top), (A, B - 0.02), (-A, B - 0.02)], fill=WATER, color=None)
    b.polygon([(-A, foot), (A, foot), (A, top), (-A, top)], fill=tint("membrane", 0.72), color=None)
    b.polygon([(-A, 0), (A, 0), (A, foot), (-A, foot)], fill=tint("membrane", 0.45), color=None)
    b.path([(-A, top), (A, top)], color="ink", width=0.8)
    say(b, -A + 0.06, B - 0.16, "oxygen", pos="right", gap=0.5)
    say(b, 0.0, 0.14, "sulfide")
    h = 0.155
    for cx, cut in ((-0.62, False), (0.62, True)):
        for k in range(13):
            y0 = 0.34 + h * k
            if cut and k in (6, 7):
                continue
            b.rounded_rect(cx - 0.075, y0, cx + 0.075, y0 + h, 0.03, fill="white", color="ink", width=0.8)
        if cut:
            dots(b, [(cx + 0.032 * s, 0.34 + h * (j + 0.5) + 0.036 * t) for j in range(2, 6) for s in (1, -1) for t in (1, -1)], 1.5)
            dots(b, [(cx, 0.34 + h * (j + 0.5) + 0.036 * t) for j in range(2) for t in (1, -1)], 1.5)
        else:
            dots(b, [(cx, 0.34 + 0.08 + h * 1.0 * j) for j in range(13)], 1.5)
            b.arrow((cx + 0.20, 0.42), (cx + 0.20, 2.28), color="accent", width=1.5)
    say(b, -0.36, 1.02, "electrons", pos="right", gap=0.5)
    lead(b, (0.62 - 0.05, 0.34 + 7 * h), (0.24, 0.34 + 7 * h))
    say(b, 0.23, 0.34 + 7 * h, "gap", pos="left", gap=0.5)
    b.caption = "a chain that conducts, whole and cut"
