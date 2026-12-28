"""F12, Chapter 12, fig:f12-12-buses (section 6). A London bus, its driver and its conductor, and two bars."""

import numpy as np

from _f12_12 import FAINT, GREY, PALE, RED, SHADE, SOFT, person, put, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
X0, X1 = 0.92, 4.72             # the front of the body and the back
FLOOR, MID, ROOF = 1.40, 2.42, 3.30
BACK = 3.86                     # the platform begins here


def box(c, x0, y0, x1, y1, fill, width=1.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=width)


def bus(c):
    c.polygon([(X0 + 0.02, FLOOR - 0.12), (X1, FLOOR - 0.12), (X1, ROOF - 0.10), (X1 - 0.12, ROOF), (X0 + 0.14, ROOF), (X0 + 0.02, ROOF - 0.12), (X0 - 0.03, MID)], fill=RED, color="ink", width=1.3)
    # the bonnet, the lamp and the wing
    c.polygon([(X0 - 0.52, FLOOR - 0.12), (X0 + 0.02, FLOOR - 0.12), (X0 + 0.02, FLOOR + 0.42), (X0 - 0.46, FLOOR + 0.36), (X0 - 0.52, FLOOR + 0.28)], fill=SOFT, color="ink", width=1.2)
    for i in range(4):
        c.segment((X0 - 0.36 + 0.08 * i, FLOOR + 0.08), (X0 - 0.36 + 0.08 * i, FLOOR + 0.26), color="ink", width=0.9)
    # the cab
    box(c, X0 + 0.08, FLOOR + 0.40, X0 + 0.62, MID - 0.10, "white")
    # windows
    for i in range(4):
        u = X0 + 0.76 + 0.53 * i
        box(c, u, FLOOR + 0.42, u + 0.45, MID - 0.10, FAINT, 0.9)
    for i in range(7):
        u = X0 + 0.12 + 0.525 * i
        box(c, u, MID + 0.24, u + 0.44, ROOF - 0.16, FAINT, 0.9)
    c.segment((X0 - 0.02, MID + 0.08), (X1, MID + 0.08), color="ink", width=1.0)
    # the open platform and its stairs, which go up towards the front
    box(c, BACK, FLOOR, X1, MID - 0.02, "white", 1.1)
    n, rise, run = 8, (MID - 0.02 - FLOOR) / 8, 0.088
    p = [(X1 - 0.10, FLOOR)]
    for i in range(n):
        x = X1 - 0.10 - i * run
        p += [(x, FLOOR + (i + 1) * rise), (x - run, FLOOR + (i + 1) * rise)]
    p += [(BACK, MID - 0.02), (BACK, FLOOR)]
    c.polygon([(max(x, BACK), y) for x, y in p], fill=GREY, color="ink", width=0.9)
    return rise, run


def wheels(c):
    for x in (X0 - 0.12, 3.36):
        c.circle((x, FLOOR - 0.14), 0.235, fill="ink", color="ink", width=1.0)
        c.circle((x, FLOOR - 0.14), 0.125, fill=PALE, color="ink", width=0.8)
    c.segment((0.10, FLOOR - 0.38), (W - 0.10, FLOOR - 0.38), color="ink", width=1.2)


@figure("f12-12-buses", size=(W, H), aspect="equal",
        alt="A double-decker bus from the side. The driver sits in the cab, and the conductor climbs the stairs at the back. Below, two bars: drivers 27 and conductors 19 new cases a year among 10,000 men.")
def buses(c):
    c.view(0, W, 0, H)
    rise, run = bus(c)
    # the driver, seen from the chest up behind the window; the door of the cab hides the rest
    s = 0.92
    q = put(X0 + 0.40, FLOOR - 0.02, s, flip=True)
    person(c, q, (0.0, 0.42), (0.02, 0.72), [(0.10, 0.56), (0.24, 0.62)], [(0.12, 0.58), (0.24, 0.64)], [(0.02, 0.42), (0.03, 0.40)], [(0.02, 0.42), (0.03, 0.40)], (0.035, 0.825), shirt="accent", k=0.8)
    box(c, X0 + 0.04, FLOOR - 0.06, X0 + 0.66, FLOOR + 0.40, RED, 1.0)
    c.segment((X0 + 0.14, FLOOR + 0.40), (X0 + 0.20, FLOOR + 0.62), color="ink", width=2.2)
    # the conductor on the second and third step
    s = 0.76
    fx, fy = X1 - 0.10 - 0.55 * run, FLOOR + rise
    q = put(fx, fy + 0.03, s, flip=True)
    lift, step = 2 * rise / s, 2 * run / s
    person(c, q, (0.03, 0.53), (0.09, 0.81), [(0.16, 0.66), (0.26, 0.70)], [(0.18, 0.68), (0.27, 0.76)], [(0.22, 0.45), (step, lift)], [(0.05, 0.28), (-0.02, 0.0)], (0.115, 0.91), shirt="accent", k=0.8)
    wheels(c)
    x0, k = 1.42, 0.098
    say(c, x0 - 0.06, 0.86, "new cases a year among 10,000 men", pos="right")
    for y, name, n, f in ((0.58, "drivers", 27, "accent"), (0.24, "conductors", 19, SHADE)):
        box(c, x0, y - 0.13, x0 + n * k, y + 0.13, f, 1.0)
        say(c, x0 - 0.08, y, name, pos="left")
        say(c, x0 + n * k + 0.08, y, str(n), pos="right")
    c.segment((x0, 0.06), (x0, 0.76), color="ink", width=1.4)


assert np.isclose(19 / 27, 0.70, atol=0.01)
