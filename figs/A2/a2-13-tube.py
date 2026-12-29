"""A2, Chapter 13, fig:a2-13-tube (section 3). The tube of the reference man uncoiled to scale (ICRP 89), and the pH a capsule measured (Evans and others 1988)."""

import numpy as np

from _a2_13 import FAINT, GREY, GUT, JUICE, LINING, line, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
X0 = 0.44
S = (W - 0.04 - X0) / 448.0          # inches for one centimetre; the stomach gets 30 cm of the page and has no length
OES, STO, SMALL, LARGE = 28, 30, 280, 110
WIDE = 5                             # the width is drawn five times too large


@figure("a2-13-tube", size=(W, H), aspect="equal",
        alt="The gut drawn as one straight tube to scale, from left to right: the oesophagus, 28 centimetres, the stomach as a wide bag, the small intestine, 280 "
            "centimetres, in three parts, and the wider large intestine, 110 centimetres. Below it, on the same scale, is a graph of the pH: between 1.0 and 2.5 "
            "in the stomach, 6.6 at the start of the small intestine, 7.5 at its end, 6.4 at the start of the large intestine and 7.0 on the left side. Below "
            "the graph stand the times: 7 seconds, 70 minutes, 4 hours and 36 hours.")
def tube(c):
    c.view(0, W, 0, H)
    a = X0
    b = a + OES * S
    d = b + STO * S
    e = d + SMALL * S
    f = e + LARGE * S
    y = 2.92
    top, low = 1.92, 0.52
    q = lambda v: low + (v - 0.0) * (top - low) / 8
    # bands that join the tube and the graph
    for x0, x1 in ((b, d), (e, f)):
        c.polygon([(x0, low), (x1, low), (x1, y - 0.1), (x0, y - 0.1)], fill=FAINT, color=None)
    # the tube
    r1, r2 = 2.5 * S * WIDE / 2, 4.8 * S * WIDE / 2
    c.polygon([(a, y - 0.05), (b + 0.05, y - 0.05), (b + 0.05, y + 0.05), (a, y + 0.05)], fill=GUT, color="ink", width=1.0)
    c.polygon([(d - 0.03, y - r1), (e + 0.05, y - r1), (e + 0.05, y + r1), (d - 0.03, y + r1)], fill=LINING, color="ink", width=1.0)
    for x in (d + 0.08 * SMALL * S, d + 0.45 * SMALL * S):
        c.segment((x, y - r1), (x, y + r1), color="ink", width=1.0)
    big = [(e, y - r2 * 0.95)]
    n = 7
    for k in range(n):
        x0, x1 = e + (f - e) * k / n, e + (f - e) * (k + 1) / n
        big += [(x0 + 0.03, y - r2), ((x0 + x1) / 2, y - r2 * 1.12), (x1 - 0.03, y - r2)]
    low_side = np.array(big[1:])
    high = low_side.copy()
    high[:, 1] = 2 * y - high[:, 1]
    c.polygon(np.vstack([low_side, high[::-1]]), fill=GUT, color="ink", width=1.0)
    c.polygon(sh.spline([(b, y + 0.05), (b + 0.05, y + 0.20), (b + 0.18, y + 0.22), (d - 0.02, y + 0.10), (d + 0.01, y + r1), (d + 0.01, y - r1), (d - 0.03, y - 0.14), (b + 0.14, y - 0.24), (b + 0.03, y - 0.16), (b, y - 0.05)], 8, closed=True), fill=GUT, color="ink", width=1.0)
    # the names above and the lengths under the tube
    say(c, a - 0.40, y + 0.42, "oesophagus", pos="right")
    say(c, (b + d) / 2 + 0.34, y + 0.42, "stomach", pos="right")
    c.path([(a + 0.14, y + 0.34), (a + 0.14, y + 0.07)], color="ink", width=0.6)
    c.path([(b + 0.22, y + 0.24), (b + 0.42, y + 0.36)], color="ink", width=0.6)
    say(c, (d + e) / 2 + 0.25, y + 0.42, "small intestine")
    say(c, (e + f) / 2, y + 0.42, "large intestine")
    say(c, (a + b) / 2 - 0.12, y - 0.24, r"28 cm")
    say(c, (d + e) / 2, y - 0.24, r"280 cm")
    say(c, (e + f) / 2, y - 0.32, r"110 cm")
    # the graph
    c.segment((a, low), (f, low), color="ink", width=0.9)
    c.segment((a, low), (a, top + 0.04), color="ink", width=0.9)
    for v in (2, 4, 6, 8):
        c.segment((a - 0.05, q(v)), (a, q(v)), color="ink", width=0.9)
        c.text((a - 0.08, q(v)), str(v), pos="left")
    say(c, a - 0.18, top + 0.22, "pH")
    m = (b + d) / 2
    c.polygon([(m - 0.06, q(1.0)), (m + 0.06, q(1.0)), (m + 0.06, q(2.5)), (m - 0.06, q(2.5))], fill="accent", color="ink", width=0.7)
    pts = [(d + 0.14, 6.6, 0.5), (e - 0.10, 7.5, 0.4), (e + 0.12, 6.4, 0.4), (e + 0.78 * LARGE * S, 7.0, 0.7)]
    line(c, (m, q(2.5)), (m + 0.1, q(4.6)), (pts[0][0], q(6.6)), color="accent", width=1.4)
    c.path([(x, q(v)) for x, v, _ in pts], color="accent", width=1.4)
    for x, v, s in pts:
        c.segment((x, q(v - s)), (x, q(v + s)), color="ink", width=0.8)
        for z in (v - s, v + s):
            c.segment((x - 0.035, q(z)), (x + 0.035, q(z)), color="ink", width=0.8)
        c.circle((x, q(v)), 0.042, fill="accent", color="ink", width=0.6)
    say(c, m + 0.12, q(1.7), "1.0 to 2.5", pos="right")
    say(c, pts[0][0] + 0.10, q(5.7), "6.6", pos="right")
    say(c, pts[1][0] - 0.08, q(6.4), "7.5", pos="left")
    say(c, pts[2][0] + 0.07, q(5.6), "6.4", pos="right")
    say(c, pts[3][0], q(5.45), "7.0")
    # the times
    say(c, a - 0.38, 0.14, "time", pos="right")
    say(c, (a + b) / 2 - 0.02, 0.34, "7 s")
    say(c, m + 0.05, 0.14, "70 min")
    say(c, (d + e) / 2, 0.34, "4 hours")
    say(c, (e + f) / 2, 0.34, "36 hours")
