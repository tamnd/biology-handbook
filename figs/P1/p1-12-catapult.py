"""P1, Chapter 12, fig:p1-12-catapult (section 3). The ring of a fern spore sac opens and snaps back, in three steps."""

import math

import numpy as np

from _p1_12 import DIP, DIPS, HAP, WATER, line, w
from bhb.figlib import figure

PANELS = 3
CELLS = 13
W, H = w(1), 2.45
HIGH = 0.13


def ring(c, base, start, turn, long, full=True, bubble=False, thin=1.0):
    """13 cells in a row from `base`: the first goes in the direction `start`, and each turns by `turn` degrees. Returns the inner line."""
    a, p, inner, norm = math.radians(start), np.array(base, float), [], []
    for k in range(CELLS + 1):
        inner.append(p.copy())
        norm.append(np.array([-math.sin(a), math.cos(a)]))
        p = p + long * np.array([math.cos(a), math.sin(a)])
        a += math.radians(turn)
    inner, norm = np.array(inner), np.array(norm)
    outer = inner + norm * HIGH
    for k in range(CELLS):
        m = (outer[k] + outer[k + 1]) / 2 + (norm[k] + norm[k + 1]) / 2 * (0.035 if full else -0.035)
        t = np.linspace(0, 1, 9)[:, None]
        cap = (1 - t) ** 2 * outer[k] + 2 * t * (1 - t) * (2 * m - (outer[k] + outer[k + 1]) / 2) + t**2 * outer[k + 1]
        c.polygon(np.vstack([[inner[k]], cap, [inner[k + 1]]]), fill="white" if bubble else WATER, color=None)
        if bubble:
            mid = (inner[k] + inner[k + 1] + outer[k] + outer[k + 1]) / 4
            c.circle(mid, 0.036, fill="white", color="water", width=0.9)
        c.path(cap, color="ink", width=0.5)
    for k in range(CELLS + 1):
        c.path([inner[k], outer[k]], color="ink", width=1.7)
    c.path(inner, color="ink", width=2.2)
    return inner, outer, norm


def stalk(c):
    line(c, (0.02, -0.98), (0.0, -0.72), (0.0, -0.46), width=5.2)
    line(c, (0.02, -0.98), (0.0, -0.72), (0.0, -0.46), width=3.8, color=DIP)


def spores(c, pts, r=0.055):
    for x, y in pts:
        c.circle((x, y), r, fill=HAP, color="ink", width=0.6)


CLOSED = dict(base=(0.0, -0.44), start=171, turn=-18, long=0.137)
HEAP = [(-0.20, -0.18), (-0.06, -0.26), (0.09, -0.20), (0.22, -0.10), (-0.26, -0.03), (-0.12, -0.09), (0.03, -0.06), (0.15, 0.04), (0.27, 0.05), (-0.24, 0.13), (-0.09, 0.07), (0.05, 0.11), (-0.12, 0.23), (0.03, 0.26), (0.19, 0.18)]


@figure("p1-12-catapult", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="A strip of three panels. Panel a: a closed round spore sac on a stalk, with a ring of thirteen cells over its back, full of water, and spores "
            "inside. Panel b: water leaves the ring as thin arrows, the ring is bent open backwards and carries spores in a cup at its end. Panel c: bubbles are in "
            "the cells of the ring, the ring has sprung back, and the spores fly away.")
def strip(a, b, d):
    for c in (a, b, d):
        c.view(-1.0, 1.0, -1.02, 0.98)
    c = a
    stalk(c)
    c.circle((0, 0), 0.44, fill=DIPS, color="ink", width=0.7)
    spores(c, HEAP)
    ring(c, **CLOSED)
    c.caption = "full of water"

    c = b
    stalk(c)
    # the lower half stays on the stalk, the upper half goes with the end of the ring
    t = np.radians(np.linspace(-95, 25, 24))
    low = np.stack([0.44 * np.cos(t), 0.44 * np.sin(t)], 1)
    c.polygon(np.vstack([[(-0.02, -0.44)], low, [(0.24, -0.02), (0.06, -0.16)]]), fill=DIPS, color="ink", width=0.7)
    spores(c, [(0.10, -0.30), (0.22, -0.24), (0.31, -0.13), (0.18, -0.12), (0.32, 0.02)])
    inner, outer, norm = ring(c, (-0.02, -0.44), 80, 7.4, 0.103, full=False)
    e, n = inner[-1], norm[-1]
    u = np.array([n[1], -n[0]])
    # the cup on the inner side of the last cells
    cup = [inner[-5], inner[-5] - norm[-5] * 0.12, e - n * 0.30 - u * 0.12, e - n * 0.33 + u * 0.12, e + u * 0.05, e]
    c.spline(cup, fill=DIPS, color="ink", width=0.7, closed=True)
    m = e - n * 0.15 - u * 0.10
    spores(c, [m, m + n * 0.10 + u * 0.05, m - n * 0.10 - u * 0.01, m - u * 0.13 + n * 0.05, m + u * 0.13 - n * 0.06, m - u * 0.13 - n * 0.06])
    ring(c, (-0.02, -0.44), 80, 7.4, 0.103, full=False)
    for k in (2, 5, 8, 11):
        p = (outer[k] + outer[k + 1]) / 2 + norm[k] * 0.05
        c.arrow(p, p + norm[k] * 0.20, color="water", width=0.8)
    c.caption = "water leaves"

    c = d
    stalk(c)
    c.polygon(np.vstack([[(-0.02, -0.44)], low, [(0.24, -0.02), (0.06, -0.16)]]), fill=DIPS, color="ink", width=0.7)
    ring(c, base=(0.0, -0.44), start=171, turn=-16.6, long=0.137, bubble=True)
    spores(c, [(0.55, 0.34), (0.66, 0.20), (0.62, 0.52), (0.78, 0.38), (0.74, 0.66), (0.90, 0.54), (0.88, 0.24), (0.56, 0.72), (0.90, 0.80), (0.72, 0.86)], 0.05)
    for an in (18, 38, 58):
        v = np.array([math.cos(math.radians(an)), math.sin(math.radians(an))])
        c.path([np.array([0.30, 0.08]) + v * 0.04, np.array([0.30, 0.08]) + v * 0.19], color="muted", width=0.9)
    c.caption = "gas bubbles, and back"
