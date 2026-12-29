"""E4, Chapter 8, fig:e4-08-nautiloid (03-the-long-straight-shells.md). A straight nautiloid cut open, and the largest Endoceras beside a person.

(a) is a general straight nautiloid: walls, a tube and an open room; the body is restored after living cephalopods.
(b) uses the numbers of Klug and co-workers (2025): a shell of 5.73 m, worked out from a piece of 3 m with the guess that
the open room took 30 percent of the length. The width of the cone is one ninth of its length, a choice of this drawing."""

import numpy as np

from _e4_08 import HARD, SOFT, W, arms, bar, cone, curve, lead, person, say
from bhb.figlib import figure

H = 3.5


@figure("e4-08-nautiloid", size=(W, H), aspect="equal",
        alt="Above, a straight shell cut open with eight walls, a thin tube and a body in the open room. Below, a cone of 5.73 metres with a full middle part of 3 metres, beside a person.")
def nautiloid(c):
    c.view(0, W, 0, H)
    say(c, 0.03, 3.36, "(a)", pos="right")
    tip, end, wide = (0.15, 2.68), (4.25, 2.68), 0.86
    at = cone(c, tip, end, wide, walls=8, room=0.30, tube=True, fill=None, width=1.0, outline=False)
    body = curve([at(1.0, 0.86), at(0.86, 0.93), at(0.735, 0.88), at(0.722, 0.5), at(0.716, 0), at(0.722, -0.5), at(0.735, -0.88), at(0.86, -0.93), at(1.0, -0.86)], 6)
    c.polygon(body, fill=SOFT, color=None)
    c.path(body, color="ink", width=0.7)
    arms(c, 4.29, 2.68, 0.86)
    for m in (1, -1):
        c.path([at(0.004, 0), at(1, m)], color="ink", width=2.2)
    say(c, 3.62, 3.36, "open room with the body")
    lead(c, (3.62, 3.27), (3.62, 2.85))
    say(c, 1.75, 3.36, "wall")
    lead(c, (1.75, 3.27), at(0.448, 0.55))
    say(c, 0.95, 2.02, "tube")
    lead(c, (1.1, 2.11), at(0.40, -0.10))
    say(c, 2.45, 2.02, "closed room")
    lead(c, (2.45, 2.11), at(0.50, -0.5))
    # (b)
    say(c, 0.03, 1.72, "(b)", pos="right")
    m1 = 0.735                      # inches for one metre
    x0, y, L = 0.12, 0.78, 5.73
    wd = L / 9 * m1
    a, b = 1.45, 4.45               # the piece of 3 m; its place in the shell is a choice
    tipx, endx = x0, x0 + L * m1
    f = lambda t: wd * t / L / 2                                                     # noqa: E731
    c.path([(tipx, y), (x0 + a * m1, y + f(a))], color="ink", width=1.0, dash="dashed")
    c.path([(tipx, y), (x0 + a * m1, y - f(a))], color="ink", width=1.0, dash="dashed")
    c.path([(x0 + b * m1, y + f(b)), (endx, y + f(L)), (endx, y - f(L)), (x0 + b * m1, y - f(b))], color="ink", width=1.0, dash="dashed")
    c.polygon([(x0 + a * m1, y + f(a)), (x0 + b * m1, y + f(b)), (x0 + b * m1, y - f(b)), (x0 + a * m1, y - f(a))], fill=HARD, color="ink", width=1.0)
    t = a + 0.10
    while t < b - 0.03:
        c.spline([(x0 + t * m1, y + f(t)), (x0 + t * m1 + 0.02, y), (x0 + t * m1, y - f(t))], color="ink", width=0.5)
        t += 0.17
    ground = y - f(L)
    person(c, 4.90, ground, 1.7 * m1)
    c.segment((x0, ground - 0.012), (W - 0.05, ground - 0.012), color="muted", width=1.0)
    say(c, x0 + (a + b) / 2 * m1, 1.22, "found: 3 m")
    y1 = 0.38
    for k in range(6):
        c.segment((x0 + k * m1, y1 - 0.035), (x0 + k * m1, y1 + 0.035), color="ink", width=0.9)
        say(c, x0 + k * m1, y1 - 0.14, f"{k}" if k else "0")
    c.segment((x0, y1), (endx, y1), color="ink", width=0.9)
    c.segment((endx, y1 - 0.035), (endx, y1 + 0.035), color="ink", width=0.9)
    say(c, endx, y1 - 0.14, "5.73 m")
