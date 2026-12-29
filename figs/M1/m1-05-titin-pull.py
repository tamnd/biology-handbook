"""M1, Chapter 5, fig:m1-05-titin-pull (section 3). A row of domains under a pull, in four steps, and the saw of the force."""

import numpy as np

from _m1_05 import FAINT, GREY, SHADE, ball, head, inch, say, w
from bhb.figlib import figure
from bhb.figlib.tikz import MAIN

PANELS = 4
W, H = w(1), 3.58
FLOOR = 1.98


def wavy(p, q, n, size):
    """A loose line from p to q with n waves."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = np.linspace(0, 1, 40 * max(n, 1))
    d = q - p
    side = np.array([-d[1], d[0]]) / max(np.hypot(*d), 1e-9)
    return p + t[:, None] * d + (size * np.sin(2 * np.pi * n * t) * np.sin(np.pi * t) ** 0.5)[:, None] * side


def setup(c, x, tip, bend):
    """The surface and the needle: a springy arm that is held at the right, with the point of the needle at height tip."""
    c.polygon([(x - 0.52, FLOOR - 0.10), (x + 0.60, FLOOR - 0.10), (x + 0.60, FLOOR), (x - 0.52, FLOOR)], fill=GREY, color="ink", width=0.6)
    root = np.array([x + 0.60, tip + 0.17 + bend])
    end = np.array([x - 0.06, tip + 0.17])
    t = np.linspace(0, 1, 30)
    arm = np.stack([end[0] + (root[0] - end[0]) * t, end[1] + (root[1] - end[1]) * (1.5 * t - 0.5 * t**3)], axis=1)
    c.polygon([(x - 0.05, tip + 0.16), (x + 0.05, tip + 0.16 + bend * 0.2), (x, tip)], fill="ink", color="ink", width=0.4)
    c.path(arm, color="ink", width=2.4)
    c.polygon([(root[0] - 0.02, root[1] - 0.07), (root[0] + 0.10, root[1] - 0.07), (root[0] + 0.10, root[1] + 0.07), (root[0] - 0.02, root[1] + 0.07)],
              fill=FAINT, color="ink", width=0.8)


def row(c, x, places, tip, loop=False):
    """The chain from the surface to the needle through the balls at these heights."""
    r = 0.095
    stops = [FLOOR, *places, tip]
    for k in range(4):
        a = stops[k] + (r if k else 0)
        b = stops[k + 1] - (r if k < 3 else 0)
        if loop and k in (1, 2):
            continue
        c.path(wavy((x, a), (x, b), 0, 0), color="accent", width=1.3)
    for k, y in enumerate(places):
        if loop and k == 1:
            a, b = places[0] + r, places[2] - r
            c.path(wavy((x, a), (x, b), 4 if loop == "wide" else 2, 0.13 if loop == "wide" else 0.03), color="accent", width=1.3)
        else:
            ball(c, x, y, r, fill=SHADE, color="accent", width=1.1)


@figure("m1-05-titin-pull", size=(W, H), aspect="equal",
        alt="Four numbered panels in a row above a graph. Each panel shows a surface below, three balls on a chain and a needle on a springy arm on top. 1: slack "
            "chain. 2: tight chain, bent arm. 3: the middle ball has opened into a long loop, and the arm is straight again. 4: the longer chain is tight again "
            "and the arm is bent. Below, a graph of force against length with a sawtooth line: slow rise, peak, sudden fall, again and again. The numbers 1 to 4 "
            "mark the places on the line. A bar between two peaks reads 25 to 28 nanometres.")
def pull(c):
    inch(c, W, H)
    xs = [0.62, 1.94, 3.26, 4.58]
    F = FLOOR
    setup(c, xs[0], F + 0.80, 0)
    x = xs[0]
    balls = [(x - 0.16, F + 0.20), (x + 0.17, F + 0.36), (x - 0.15, F + 0.55)]
    c.spline([(x, F), (x + 0.04, F + 0.07), (x - 0.05, F + 0.10), balls[0], (x - 0.02, F + 0.30), (x + 0.04, F + 0.22), balls[1], (x + 0.12, F + 0.52), (x, F + 0.44),
              balls[2], (x - 0.10, F + 0.70), (x + 0.03, F + 0.68), (x, F + 0.80)], color="accent", width=1.3)
    for p in balls:
        ball(c, *p, 0.095, fill=SHADE, color="accent", width=1.1)
    setup(c, xs[1], F + 0.92, 0.16)
    row(c, xs[1], [F + 0.21, F + 0.46, F + 0.71], F + 0.92)
    setup(c, xs[2], F + 1.05, 0)
    row(c, xs[2], [F + 0.21, F + 0.52, F + 0.84], F + 1.05, loop="wide")
    setup(c, xs[3], F + 1.19, 0.16)
    row(c, xs[3], [F + 0.21, F + 0.60, F + 0.98], F + 1.19, loop="tight")
    for k, x in enumerate(xs):
        head(c, x - 0.46, 3.44, str(k + 1))
    # the saw
    x0, y0, x1, y1 = 0.55, 0.42, 5.05, 1.62
    c.arrow((x0, y0), (x1 + 0.12, y0), color="ink", width=0.8)
    c.arrow((x0, y0), (x0, y1 + 0.08), color="ink", width=0.8)
    say(c, (x0 + x1) / 2, 0.20, "distance between needle and surface")
    c.text((0.30, (y0 + y1) / 2), r"\rotatebox{90}{force}")
    gap, first, peak = 0.92, 1.62, 0.80
    line = [(x0, y0 + 0.02)]
    low = x0
    tops, feet = [], []
    for k in range(4):
        px = first + gap * k
        t = np.linspace(0, 1, 40)
        base = y0 + 0.02 if k == 0 else y0 + 0.20
        rise = (np.exp(4.2 * t) - 1) / (np.exp(4.2) - 1) * 0.88 + 0.12 * t
        line += list(zip(low + (px - low) * t, base + (y0 + peak - base) * rise, strict=True))
        tops.append((px, y0 + peak))
        if k < 3:
            line.append((px + 0.02, y0 + 0.20))
            low = px + 0.02
            feet.append((low, y0 + 0.20))
    line += [(tops[-1][0] + 0.02, y0 + 0.02), (x1 - 0.05, y0 + 0.02)]
    c.path(line, color="accent", width=1.4, layer=MAIN)
    marks = [(line[21], (-0.02, 0.17)), (tops[0], (-0.15, 0.04)), (feet[0], (0.13, -0.10)), (tops[1], (-0.15, 0.04))]
    for k, ((px, py), (dx, dy)) in enumerate(marks):
        c.circle((px, py), 0.028, fill="ink", color=None, layer=MAIN)
        head(c, px + dx, py + dy, str(k + 1))
    a, b, h = tops[2][0], tops[3][0], y0 + peak + 0.13
    c.path([(a, h), (b, h)], color="ink", width=1.0)
    for q in (a, b):
        c.path([(q, h - 0.05), (q, h + 0.05)], color="ink", width=1.0)
    say(c, (a + b) / 2, h + 0.15, "25 to 28 nm")
