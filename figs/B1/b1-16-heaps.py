"""B1, Chapter 16, fig:b1-16-heaps (section 4). Four compost heaps to one scale with the model T = q L / (6 h). One metre is 0.72 inches."""

import numpy as np

from _b1_16 import say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.50
M = 0.72
Q, LOSS = 600.0, 5.0
FLOOR = 0.32
ROWS = ((0.25, 5, 0.90), (0.5, 10, 0.74), (1.0, 20, 0.50), (2.0, 40, 0.12))
for side, deg, _ in ROWS:
    assert abs(Q * side / (6 * LOSS) - deg) < 1e-9


def person(c, x, tall):
    s = tall
    ink = tint("ink", 0.45)
    c.circle((x, FLOOR + 0.93 * s), 0.065 * s, fill=ink, color=None)
    c.polygon(sh.spline(np.array([(-0.115, 0.80), (-0.04, 0.845), (0.04, 0.845), (0.115, 0.80), (0.135, 0.62), (0.13, 0.46), (0.095, 0.46), (0.085, 0.64), (0.08, 0.46), (0.075, 0.0), (0.015, 0.0),
                                    (0.0, 0.42), (-0.015, 0.0), (-0.075, 0.0), (-0.08, 0.46), (-0.085, 0.64), (-0.095, 0.46), (-0.13, 0.46), (-0.135, 0.62)]) * [s, 0.965 * s] + [x, FLOOR + 0.035 * s], 3, closed=True), fill=ink, color=None)


@figure("b1-16-heaps", size=(W, H), aspect="equal",
        alt="Four compost heaps drawn as cubes to one scale, with sides of 0.25, 0.5, 1 and 2 metres. A person beside them reaches a little below the top of the "
            "largest. Above each stands its difference to the air in the model: 5, 10, 20 and 40 degrees.")
def heaps(c):
    c.view(0, W, 0, H)
    c.segment((0.02, FLOOR), (W - 0.02, FLOOR), color="ink", width=1.2)
    x = 0.26
    for side, deg, pale in ROWS:
        s = side * M
        d = 0.28 * s
        a = [(x, FLOOR), (x + s, FLOOR), (x + s, FLOOR + s), (x, FLOOR + s)]
        fill = tint("accent", pale)
        c.polygon(a, fill=fill, color="ink", width=1.0)
        c.polygon([a[3], a[2], (x + s + d, FLOOR + s + d), (x + d, FLOOR + s + d)], fill=tint("accent", min(0.95, pale + 0.12)), color="ink", width=1.0)
        c.polygon([a[1], (x + s + d, FLOOR + d), (x + s + d, FLOOR + s + d), a[2]], fill=tint("accent", max(0.0, pale - 0.10)), color="ink", width=1.0)
        name = {0.25: "0.25 m", 0.5: "0.5 m", 1.0: "1 m", 2.0: "2 m"}[side]
        say(c, x + s / 2, 0.14, name)
        say(c, x + (s + d) / 2, FLOOR + s + d + 0.15, f"+{deg} degrees")
        x += s + d + {0.25: 0.50, 0.5: 0.30, 1.0: 0.22, 2.0: 0}[side]
    person(c, W - 0.22, 1.7 * M)
