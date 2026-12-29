"""P1, Chapter 4, fig:p1-04-root-marks (section 1). The marked root of a broad bean before and after 24 hours, with the numbers of Sachs (1882)."""

import numpy as np

from _p1_04 import FAINT, GREY, PALE, STEM, YOUNG, oval, say, w
from bhb.figlib import figure

W, H = w(1), 3.50
GAIN = [1.5, 5.8, 8.2, 3.5, 1.6, 1.3, 0.5, 0.3, 0.2, 0.1]
MM = 2.42 / 33.0
TOP = 2.62


def root(c, x, zones):
    """Zones from the tip; the last one ends at the seed. Returns the heights of the marks, from the seed down."""
    long = sum(zones) * MM
    a = 0.115
    s = np.linspace(0, 1, 13)
    side = [(x - a, TOP), (x - a, TOP - long + 0.12)]
    tip = [(x - a * np.cos(np.pi * u), TOP - long + 0.12 - 0.12 * np.sin(np.pi * u)) for u in s[1:-1]]
    c.polygon([*side, *tip, (x + a, TOP - long + 0.12), (x + a, TOP)], fill="white", color="ink", width=0.9)
    y = TOP
    ys = [y]
    for z in reversed(zones):
        y -= z * MM
        ys.append(y)
    for k, y in enumerate(ys[:-1]):
        b = a
        if y - ys[-1] < 0.12:
            b = a * np.sqrt(max(0, 1 - ((0.12 - (y - ys[-1])) / 0.12) ** 2))
        if k:
            c.segment((x - b, y), (x + b, y), color="ink", width=1.4)
    return ys


@figure("p1-04-root-marks", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: two roots side by side, drawn to one scale. On the left the root at the start, 10 millimetres long below the seed, with ten equal zones. On the right "
            "the same root after 24 hours, 33 millimetres long. Zone 3 is now 9.2 millimetres long, zone 2 is 6.8, zone 4 is 4.5, and the zones 8 to 10 look the "
            "same as before. Panel b: bars for the gain of each zone, from 1.5 at the tip over 5.8 and 8.2 down to 0.1 in zone 10.")
def marks(a, b):
    a.view(0, 2.60, 0, 3.10)
    for x in (0.55, 1.55):
        a.polygon(oval(x, TOP + 0.10, 0.34, 0.15), fill=PALE, color="ink", width=0.9)
    p = root(a, 0.55, [1.0] * 10)
    q = root(a, 1.55, [1 + g for g in GAIN])
    for u, v in zip(p, q, strict=True):
        a.path([(0.55 + 0.14, u), (1.55 - 0.14, v)], color="muted", width=0.5, dash="dashed")
    say(a, 0.55, 2.98, "start")
    say(a, 1.55, 2.98, "after 24 h")
    mid = [(q[k] + q[k + 1]) / 2 for k in range(10)]
    for z in (1, 2, 3, 4, 5):
        say(a, 1.72, mid[10 - z], f"{z}: {1 + GAIN[z - 1]:.1f} mm", pos="right")
    a.caption = "one root, marked with ink"
    b.view(0, 2.60, 0, 3.10)
    say(b, 0.03, 2.98, "zone", pos="right")
    say(b, 1.45, 2.98, "gain in mm")
    for z, g in enumerate(GAIN, 1):
        y = 0.28 + 0.262 * (z - 1)
        say(b, 0.28, y, str(z))
        b.polygon([(0.48, y - 0.085), (0.48 + g * 0.205, y - 0.085), (0.48 + g * 0.205, y + 0.085), (0.48, y + 0.085)], fill=STEM if z in (2, 3, 4) else FAINT, color="ink", width=0.8)
        say(b, 0.52 + g * 0.205, y, f"{g:.1f}", pos="right")
    b.path([(0.48, 0.14), (0.48, 2.78)], color="ink", width=1.0)
    b.caption = "zone 1 is the tip"
    _ = GREY, YOUNG
