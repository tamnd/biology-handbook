"""F12, Chapter 12, fig:f12-12-opening-plate (index.md). Three heights of one staircase."""

import numpy as np

from _f12_12 import FAINT, drop, heart, person, put, say, shopping, w
from bhb.figlib import figure

W, H = w(1), 3.50
RISE, RUN, N = 0.142, 0.245, 9
X0, Y0 = 1.42, 0.68
S = 1.38


def stairs(c):
    top = [(0.03, Y0), (X0, Y0)]
    for i in range(N):
        top += [(X0 + i * RUN, Y0 + (i + 1) * RISE), (X0 + (i + 1) * RUN, Y0 + (i + 1) * RISE)]
    xe, ye = X0 + (N - 1) * RUN, Y0 + N * RISE
    top[-1] = (W - 0.02, ye)
    low = [(W - 0.02, ye - 0.13), (xe + 0.10, ye - 0.13), (X0 + 0.16, Y0 - 0.12), (0.03, Y0 - 0.12)]
    c.polygon(top + low, fill=FAINT, color="ink", width=1.0)


def rail(c):
    h = 0.62
    a, b = (X0 + 0.10, Y0 + RISE + h), (X0 + (N - 1) * RUN + 0.10, Y0 + N * RISE + h)
    for i in range(0, N, 2):
        x, y = X0 + i * RUN + 0.10, Y0 + (i + 1) * RISE
        c.segment((x, y), (x, y + h), color="muted", width=1.1)
    c.segment((W - 0.22, b[1]), (W - 0.22, b[1] - h), color="muted", width=1.1)
    c.path([a, b, (W - 0.10, b[1])], color="ink", width=2.4)


@figure("f12-12-opening-plate", size=(W, H), aspect="equal",
        alt="A staircase with the same person three times: at the foot with a full shopping bag, halfway with one hand on the rail, and at the top, leaning on the rail with an open mouth and "
            "drops of sweat. Under each stands a small heart, larger each time, with the numbers 72, 112 and 128.")
def plate(c):
    c.view(0, W, 0, H)
    stairs(c)
    rail(c)
    # at the foot
    q = put(0.66, Y0 + 0.05, S)
    person(c, q, (0.0, 0.50), (0.01, 0.80), [(0.0, 0.62), (0.035, 0.475)], [(-0.05, 0.62), (-0.02, 0.48)], [(0.03, 0.27), (0.035, 0.0)], [(-0.01, 0.27), (-0.05, 0.0)], (0.025, 0.905),
           carry=lambda: shopping(c, q, 0.045, 0.475))
    # halfway: the front foot is two steps higher than the back foot
    k = 4
    fx, fy = X0 + k * RUN + 0.08, Y0 + (k + 1) * RISE
    q = put(fx, fy + 0.05, S)
    lift = RISE / S
    step = RUN / S
    person(c, q, (0.03, 0.55), (0.10, 0.83), [(0.13, 0.66), (0.165, 0.535)], [(0.185, 0.66), (0.29, 0.63)], [(0.215, 0.44), (step + 0.0, lift)], [(0.05, 0.30), (-0.02, 0.0)], (0.125, 0.93), tilt=0,
           carry=lambda: shopping(c, q, 0.175, 0.535))
    # at the top: bent over the rail
    ye = Y0 + N * RISE
    q = put(X0 + (N - 1) * RUN + 0.62, ye + 0.05, S)
    person(c, q, (0.0, 0.50), (0.15, 0.76), [(0.20, 0.55), (0.34, 0.435)], [(0.24, 0.58), (0.38, 0.44)], [(0.03, 0.26), (0.015, 0.0)], [(-0.05, 0.27), (-0.10, 0.0)], (0.205, 0.85), tilt=-8, mouth=True)
    for x, y, s, a in ((0.36, 0.93, 0.075, 15), (0.39, 0.82, 0.065, 5), (0.33, 0.73, 0.06, 0), (0.29, 1.0, 0.06, 25)):
        px, py = q([(x, y)])[0]
        drop(c, px, py, s * 1.6, fill="white", angle=a, k=1.1)
    bag = put(X0 + (N - 1) * RUN + 0.42, ye, S)
    shopping(c, bag, 0.0, 0.27)
    for x, s, n in ((0.66, 0.20, "72"), (2.62, 0.27, "112"), (4.05, 0.33, "128")):
        heart(c, x - 0.17, 0.26, s)
        say(c, x + 0.06, 0.26, n, pos="right")


assert np.isclose(RISE / RUN, 0.58, atol=0.01)
