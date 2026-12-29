"""A2, Chapter 6, fig:a2-06-ruler (02-a-ruler-that-falls.md). Part a: the time of a fall from rest at each mark. Part b: twenty catches, made up for the example of the section."""

import math

import numpy as np

from _a2_06 import SHADE, SKIN, closed, say, tube, w
from bhb.figlib import figure

W, H = w(1), 3.55
MS = {5: 101, 10: 143, 15: 175, 20: 202, 25: 226, 30: 247}
CM = [26, 19, 23, 15, 22, 20, 31, 18, 24, 21, 17, 25, 20, 28, 22, 16, 21, 23, 19, 24]
T = [1000 * math.sqrt(2 * d / 100 / 9.81) for d in CM]
for d, t in MS.items():
    assert abs(1000 * math.sqrt(2 * d / 100 / 9.81) - t) < 0.5
MEAN, SD = np.mean(T), np.std(T, ddof=1)
assert sum(CM) == 434 and abs(MEAN - 209.4) < 0.3 and abs(SD - 19.3) < 0.2, (MEAN, SD)
K = 0.0725                     # inches for one centimetre of the ruler


@figure("a2-06-ruler", size=(W, H), aspect="equal",
        alt="Panel a: a hand with thumb and forefinger apart, seen from the side, and a ruler of 40 centimetres above it. The ruler has marks in centimetres on one side and times on "
            "the other: 101 milliseconds at 5 centimetres, 143 at 10, 175 at 15, 202 at 20, 226 at 25, 247 at 30. The steps in time get smaller as the steps in length stay the same. "
            "Panel b: twenty dots for twenty trials, with times between 175 and 251 milliseconds, a line at the mean of 209 and a band from 190 to 229.")
def ruler(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    x0, x1, y0 = 1.02, 1.32, 0.42
    c.polygon(tube([(-0.10, 0.22), (0.30, 0.27), (0.62, 0.25)], (0.30, 0.34, 0.30)), fill=SKIN, color="ink", width=1.1)
    c.polygon([(x0, y0), (x1, y0), (x1, y0 + 40 * K), (x0, y0 + 40 * K)], fill="white", color="ink", width=1.1)
    for d in range(41):
        long = 0.13 if d % 5 == 0 else 0.06
        c.segment((x0, y0 + d * K), (x0 + long, y0 + d * K), color="ink", width=0.7)
    for d in range(0, 41, 10):
        say(c, x0 - 0.05, y0 + d * K, f"{d}", pos="left") if d else None
    say(c, x0 - 0.05, y0 + 36.5 * K, "cm", pos="left")
    for d, t in MS.items():
        c.segment((x1 - 0.12, y0 + d * K), (x1 + 0.06, y0 + d * K), color="accent", width=1.4)
        say(c, x1 + 0.10, y0 + d * K, f"{t} ms", pos="right", color="accent")
    # thumb and forefinger beside the zero
    c.polygon(closed((0.48, 0.42), (0.62, 0.52), (0.80, 0.48), (0.95, 0.52), (0.99, 0.45), (0.94, 0.37), (0.80, 0.33), (0.60, 0.26)), fill=SKIN, color="ink", width=1.0)
    c.polygon(tube([(0.46, 0.18), (0.82, 0.14), (1.18, 0.12), (1.46, 0.17), (1.61, 0.32), (1.54, 0.47)], (0.22, 0.20, 0.18, 0.17, 0.16, 0.12)), fill=SKIN, color="ink", width=1.0)
    # part b
    say(c, 2.24, H - 0.12, "(b)~time in milliseconds", pos="right")
    a0, a1, b0, b1 = 2.66, W - 0.52, 0.56, 3.10
    X = lambda k: a0 + (k - 0.5) / 20 * (a1 - a0)            # noqa: E731
    Y = lambda t: b0 + (t - 160) / 100 * (b1 - b0)           # noqa: E731
    c.polygon([(a0, Y(MEAN - SD)), (a1, Y(MEAN - SD)), (a1, Y(MEAN + SD)), (a0, Y(MEAN + SD))], fill=SHADE, color="none", width=0)
    c.segment((a0, Y(MEAN)), (a1, Y(MEAN)), color="accent", width=1.8)
    c.segment((a0, b0), (a0, b1), color="ink", width=1.0)
    c.segment((a0, b0), (a1, b0), color="ink", width=1.0)
    for t in range(160, 261, 20):
        c.segment((a0 - 0.05, Y(t)), (a0, Y(t)), color="ink", width=0.8)
        say(c, a0 - 0.08, Y(t), f"{t}", pos="left")
    for k in (1, 5, 10, 15, 20):
        c.segment((X(k), b0), (X(k), b0 - 0.05), color="ink", width=0.8)
        say(c, X(k), b0 - 0.17, f"{k}")
    say(c, (a0 + a1) / 2, 0.16, "trial")
    for k, t in enumerate(T, 1):
        c.circle((X(k), Y(t)), 0.045, fill="ink", color="ink")
    say(c, a1 + 0.05, Y(MEAN), "mean", pos="right", color="accent")
    say(c, a1 + 0.05, Y(MEAN) - 0.17, f"{MEAN:.0f}", pos="right", color="accent")
