"""F12, Chapter 12, fig:f12-12-pulse (section 2). The pulse on the stairs and after: a made-up example."""

import numpy as np

from _f12_12 import REST, SHADE, TOP, after, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
X0, X1, Y0, Y1 = 0.55, W - 0.10, 0.52, H - 0.34
LO, HI = 60, 140


def x_of(t):
    return X0 + (X1 - X0) * t / 8


def y_of(v):
    return Y0 + (Y1 - Y0) * (v - LO) / (HI - LO)


def pulse(t):
    """Flat for a minute, then a climb that slows a little, then the slide."""
    u = np.clip(t - 1, 0, 1)
    up = REST + (TOP - REST) * (1 - np.exp(-1.6 * u)) / (1 - np.exp(-1.6))
    return np.where(t < 2, up, after(np.maximum(t - 2, 0)))


@figure("f12-12-pulse", size=(W, H), aspect="equal",
        alt="The pulse in beats per minute over eight minutes. The line is flat at 72, rises to 128 in the shaded minute on the stairs, and then falls in a curve: 99 one minute after the top, "
            "85 after two and 79 after three. A dashed line marks 72.")
def chart(c):
    c.view(0, W, 0, H)
    c.polygon([(x_of(1), Y0), (x_of(2), Y0), (x_of(2), Y1), (x_of(1), Y1)], fill=SHADE, color=None)
    for v in (80, 100, 120, 140):
        c.segment((X0, y_of(v)), (X1, y_of(v)), color="light", width=0.6)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.9)
    for v in range(60, 141, 20):
        c.segment((X0, y_of(v)), (X0 - 0.05, y_of(v)), color="ink", width=0.9)
        say(c, X0 - 0.09, y_of(v), str(v), pos="left")
    for t in range(9):
        c.segment((x_of(t), Y0), (x_of(t), Y0 - 0.05), color="ink", width=0.9)
        say(c, x_of(t), Y0 - 0.17, str(t))
    say(c, (X0 + X1) / 2, 0.12, "minutes")
    say(c, 0.02, H - 0.12, "beats a minute", pos="right")
    c.segment((X0, y_of(REST)), (X1, y_of(REST)), color="ink", width=0.9, dash="dashed")
    t = np.linspace(0, 8, 321)
    c.path(np.stack([x_of(t), y_of(pulse(t))], axis=1), color="accent", width=2.2)
    say(c, x_of(1.5), Y0 + 0.13, "stairs")
    c.circle((x_of(2), y_of(TOP)), 0.05, fill="accent", color="ink", width=0.9)
    say(c, x_of(2) + 0.09, y_of(TOP) + 0.07, "128, at the top", pos="right")
    for m in (1, 2, 3):
        v = float(after(m))
        c.circle((x_of(2 + m), y_of(v)), 0.05, fill="white", color="ink", width=1.1)
        say(c, x_of(2 + m) + 0.07, y_of(v) + 0.13, str(round(v)), pos="right")
    say(c, X1, y_of(REST) - 0.14, "at rest: 72", pos="left")
