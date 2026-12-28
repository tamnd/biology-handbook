"""F12, Chapter 2, fig:f12-02-four-ways (section 3). What lemon, salt, cold and boiling do to the browning helper."""

import numpy as np

from _f12_02 import FAINT, GREY, closed, enzyme, line, put, w
from bhb.figlib import figure

W, H = w(1), 1.86


def flake(c, x, y, r):
    for i in range(3):
        a = i * np.pi / 3 + np.pi / 6
        u = np.array([np.cos(a), np.sin(a)])
        c.path([np.array([x, y]) - r * u, np.array([x, y]) + r * u], color="ink", width=1.0)
        for m in (1, -1):
            for b in (a + 0.7, a - 0.7):
                v = np.array([np.cos(b), np.sin(b)])
                p = np.array([x, y]) + m * 0.55 * r * u
                c.path([p, p + m * 0.35 * r * v], color="ink", width=0.8)


@figure("f12-02-four-ways", size=(W, H), aspect="equal", panels=4, cols=4,
        alt="Four panels with the same rounded helper. Panel a, lemon: the helper is squeezed out of shape, and drops of lemon juice lie around it. Panel b, salt: a "
            "small ball sits in the hollow and blocks it. Panel c, cold: the helper is whole, and a slow substance is far away from it, with a short arrow. Panel "
            "d, boiling: the helper has become a long loose thread.")
def four(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.62, 0.62, -0.62, 0.86)
    q = put(0, -0.10, 0.36, 14)
    enzyme(a, lambda p: q(np.asarray(p) * [0.72, 1.18]), 1.1, gape=0.40)
    for x, y in ((-0.44, 0.40), (0.02, 0.62), (0.44, 0.42), (-0.47, -0.20), (0.46, -0.28)):
        a.polygon(closed((x, y + 0.10), (x + 0.045, y), (x, y - 0.05), (x - 0.045, y), n=6), fill=FAINT, color="ink", width=0.9)
    enzyme(b, put(0, -0.14, 0.40), 1.1)
    b.circle((0, 0.07), 0.115, fill="accent", color="ink", width=0.9)
    b.circle((-0.36, 0.56), 0.115, fill="accent", color="ink", width=0.9)
    b.circle((0.42, 0.46), 0.115, fill="accent", color="ink", width=0.9)
    enzyme(d, put(0, -0.14, 0.40), 1.1)
    d.circle((-0.18, 0.66), 0.08, fill="white", color="ink", width=0.9)
    d.arrow((-0.15, 0.55), (-0.09, 0.40), width=1.2)
    flake(d, 0.40, 0.56, 0.17)
    line(e, (-0.46, 0.30), (-0.30, 0.52), (-0.12, 0.30), (-0.22, 0.02), (-0.44, -0.10), (-0.32, -0.32), (-0.05, -0.22), (0.02, 0.08), (0.20, 0.42), (0.42, 0.36),
         (0.34, 0.08), (0.20, -0.14), (0.40, -0.34), (0.52, -0.10), color=GREY, width=5.0)
    for x in (-0.30, 0.0, 0.30):
        line(e, (x, 0.60), (x + 0.05, 0.67), (x, 0.74), (x + 0.05, 0.81), color="accent", width=1.2)
    a.caption, b.caption, d.caption, e.caption = "lemon", "salt", "cold", "boiling"
