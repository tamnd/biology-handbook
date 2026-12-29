"""P1, Chapter 2, fig:p1-02-wall (02-a-wall-of-cellulose-threads.md). From the sugar chain to the hoops round a long cell. Not to scale, with few threads."""

import numpy as np

from _p1_02 import EDGE, PLASM, SAP, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
PW, PH = 1.62, 2.2
THREAD = tint("wall", 0.0)


@figure("p1-02-wall", size=(W, H), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a: a stack of straight chains of small rings, drawn side by side, making one thread. Panel b: a sheet of wall with thin threads that "
            "cross at slight angles, in a pale jelly. Panel c: a long cell with threads wound round it like the hoops of a barrel, and a cut-away window in which "
            "thin lines, the microtubules, run under the membrane in the same direction as the threads.")
def wall(a, b, d):
    for c in (a, b, d):
        c.view(0, PW, 0, PH)
    # (a) six chains of glucose rings
    r = 0.062
    for j in range(6):
        y = 1.58 - 0.142 * j
        c = a
        c.segment((0.06, y), (PW - 0.06, y), color="ink", width=0.8)
        for k in range(8):
            x = 0.16 + 0.186 * k
            ang = np.radians(np.arange(0, 360, 60))
            c.polygon(np.stack([x + 0.075 * np.cos(ang), y + r * np.sin(ang)], axis=1), fill=tint("wall", 0.55), color="ink", width=0.6)
    say(a, PW / 2, 1.98, "one chain of glucose")
    lead(a, (PW / 2, 1.86), (PW / 2, 1.70))
    say(a, PW / 2, 0.42, "side by side they")
    say(a, PW / 2, 0.24, "make a thread")
    a.caption = "a thread"
    # (b) threads in a jelly
    b.polygon([(0.08, 0.62), (PW - 0.08, 0.62), (PW - 0.08, 1.72), (0.08, 1.72)], fill="#F5EDD6", color=None)
    rs = np.random.default_rng(4)
    for k in range(17):
        y = 0.66 + 1.02 * k / 16
        s = rs.uniform(-0.16, 0.16)
        y0, y1 = np.clip([y - s, y + s], 0.65, 1.69)
        b.spline([(0.08, y0), (PW * 0.35, y0 + (y1 - y0) * 0.35 + rs.uniform(-0.02, 0.02)), (PW * 0.7, y0 + (y1 - y0) * 0.7 + rs.uniform(-0.02, 0.02)), (PW - 0.08, y1)], color=THREAD, width=1.7)
    say(b, PW / 2, 1.98, "threads")
    lead(b, (PW / 2, 1.86), (PW / 2, 1.66))
    say(b, PW / 2, 0.42, "between them a jelly")
    say(b, PW / 2, 0.24, "of other sugars")
    b.caption = "a layer"
    # (c) a long cell with hoops and a window
    x0, x1, y0, y1 = 0.30, 0.92, 0.10, 2.10
    d.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint("wall", 0.82), color=EDGE, width=1.6)
    for y in np.linspace(y0 + 0.12, y1 - 0.12, 23):
        d.spline([(x0 + 0.01, y), ((x0 + x1) / 2, y - 0.035), (x1 - 0.01, y)], color=THREAD, width=1.4)
    d.polygon([(x0 + 0.10, 0.62), (x1 - 0.10, 0.62), (x1 - 0.10, 1.22), (x0 + 0.10, 1.22)], fill=PLASM, color="ink", width=0.8)
    for y in np.linspace(0.72, 1.14, 5):
        d.spline([(x0 + 0.10, y), ((x0 + x1) / 2, y - 0.025), (x1 - 0.10, y)], color="signal", width=2.0)
    say(d, 1.03, 1.70, "hoops", pos="right")
    lead(d, (1.05, 1.70), (0.86, 1.68))
    say(d, 1.03, 0.98, "micro-", pos="right")
    say(d, 1.03, 0.80, "tubules", pos="right")
    lead(d, (1.05, 0.93), (0.84, 0.92))
    d.caption = "a long cell"
