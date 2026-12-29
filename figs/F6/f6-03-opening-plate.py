"""F6, Chapter 3, fig:f6-03-opening-plate (index.md). One question, asked of 7,324 peas: Mendel's count of 1866."""

import numpy as np

from _f6_03 import bent, bowl, head, pea, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
WRINKLED = (2, 5)


def pod(c, x, y, long, angle):
    """An open pod with seven peas in one half, and the other half behind it."""
    q = put(x, y, long, angle)
    t = np.linspace(0, 1, 40)

    def lens(up, low, dy=0.0):
        a = np.stack([t - 0.5, dy + up * np.sin(np.pi * t) ** 0.6], axis=1)
        b = np.stack([t[::-1] - 0.5, dy - low * np.sin(np.pi * t[::-1]) ** 0.6], axis=1)
        return np.vstack([a, b[1:-1]])
    c.polygon(q(lens(0.200, 0.02)), fill=tint("plastid", 0.62), color="ink", width=1.0)
    c.polygon(q(lens(0.165, -0.01)), fill=tint("plastid", 0.80), color=None)
    c.polygon(q(lens(0.075, 0.125)), fill=tint("plastid", 0.45), color="ink", width=1.1)
    c.polygon(q(lens(0.055, 0.095)), fill=tint("plastid", 0.80), color="plastid", width=0.6)
    c.path(q(sh.spline([(0.49, 0.0), (0.55, 0.02), (0.60, 0.07)], 8)), color="plastid", width=2.6)
    c.path(q(sh.spline([(-0.49, 0.0), (-0.53, 0.01), (-0.56, 0.04)], 8)), color="plastid", width=1.2)
    for i, v in enumerate(np.linspace(-0.345, 0.345, 7)):
        px, py = q([(v, -0.018)])[0]
        pea(c, px, py, (0.118, 0.135, 0.142, 0.145, 0.142, 0.135, 0.118)[i], wrinkled=i in WRINKLED, seed=i)


def heap(c, x, y, wrinkled):
    k = 0
    for row, n in ((0.05, 7), (0.17, 6), (0.29, 4), (0.40, 2)):
        for j in range(n):
            pea(c, x + (j - (n - 1) / 2) * 0.172, y + row, 0.088, wrinkled=wrinkled, seed=k, k=0.75)
            k += 1
    bowl(c, x, y + 0.04, 1.34, 0.42)


@figure("f6-03-opening-plate", size=(W, H), aspect="equal",
        alt="An open pea pod with seven peas in a row, five round and two wrinkled. An arrow leads to one pea that is held up, with the question wrinkled? beside it. Two ways lead on. The way marked no goes up to a bowl of round "
            "peas with the number 5,474. The way marked yes goes down to a bowl of wrinkled peas with the number 1,850. A thin arrow leads from the bowls back to the pod, with the words next pea.")
def plate(c):
    c.view(0, W, 0, H)
    pod(c, 1.26, 1.72, 2.25, 0)
    c.arrow((2.52, 1.62), (2.78, 1.62), width=1.3)
    pea(c, 3.02, 1.62, 0.19, wrinkled=True, seed=2, k=1.2)
    head(c, 2.96, 1.97, "wrinkled?")
    bent(c, (3.40, 1.78), (3.58, 2.05), (3.78, 2.36))
    say(c, 3.46, 2.32, "no")
    bent(c, (3.40, 1.46), (3.58, 1.25), (3.78, 1.02))
    say(c, 3.46, 1.02, "yes")
    heap(c, 4.52, 2.48, False)
    say(c, 4.52, 1.92, "5,474 round")
    heap(c, 4.52, 0.92, True)
    say(c, 4.52, 0.36, "1,850 wrinkled")
    bent(c, (3.72, 0.58), (2.70, 0.42), (1.60, 0.62), (1.26, 1.28), color="muted", width=0.9)
    say(c, 2.62, 0.22, "next pea")
