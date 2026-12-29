"""M2, Chapter 8, fig:m2-08-opening-plate. Five seconds of light with labelled carbon dioxide, and the paper afterwards."""

import numpy as np
from _m2_08 import DARKLEAF, bend, inch, lines
from bhb.figlib import figure, tint


def lamp(c, x, y, s):
    """A lamp that looks to the right (s=1) or to the left (s=-1)."""
    c.polygon([(x - s * 0.12, y - 0.14), (x + s * 0.12, y - 0.27), (x + s * 0.12, y + 0.27), (x - s * 0.12, y + 0.14)],
              fill="#8A92A0", color="ink", width=1.0)
    c.circle((x + s * 0.13, y), 0.12, n=40, fill="#FFF3C9", color="#B98518", width=0.9)
    for dy in (-0.32, 0.0, 0.32):
        c.path([(x + s * 0.32, y + 0.55 * dy), (x + s * 0.58, y + dy)], color="#B98518", width=1.2, arrow="->")
    c.segment((x, y - 0.21), (x, y - 1.2), width=2.2, color="muted")


@figure(
    "m2-08-opening-plate",
    size=(5.3, 3.3),
    alt=(
        "On the left a round flat flask of green algae between two lamps. A pipette above it lets a drop fall in. The tap at the"
        " foot of the flask is open, and the algae run into a beaker of hot alcohol below. An arrow marked 5 seconds leads to a"
        " large sheet on the right, which is empty but for one dark spot near its lower right corner."
    ))
def plate(c):
    inch(c)
    x, y = 1.5, 2.05
    lamp(c, x - 1.3, y, 1)
    lamp(c, x + 1.3, y, -1)
    # the flask: a round chamber with a neck above and a tap below
    c.path([(x - 0.1, y + 0.55), (x - 0.1, y + 0.8), (x + 0.1, y + 0.8), (x + 0.1, y + 0.55)], width=1.3, fill="white")
    c.circle((x, y), 0.6, n=80, fill="white", width=1.6)
    a = np.radians(np.linspace(152, 388, 60))
    c.path(np.stack([x + 0.545 * np.cos(a), y + 0.545 * np.sin(a)], axis=1), closed=True, fill=tint("plastid", 0.62), color=None)
    rs = np.random.RandomState(2)
    n = 0
    while n < 46:
        p = rs.uniform(-0.5, 0.5, 2)
        if np.hypot(*p) < 0.49 and p[1] < 0.2:
            c.circle((x + p[0], y + p[1]), 0.026, n=14, fill=DARKLEAF, color=DARKLEAF, width=0.2)
            n += 1
    c.path([(x - 0.06, y - 0.6), (x - 0.06, y - 0.96)], width=1.3)
    c.path([(x + 0.06, y - 0.6), (x + 0.06, y - 0.96)], width=1.3)
    c.circle((x, y - 0.74), 0.085, n=30, fill="white", width=1.2)
    c.segment((x, y - 0.67), (x, y - 0.81), width=2.0)
    # the drop
    c.path([(x - 0.035, y + 1.22), (x - 0.035, y + 0.98), (x, y + 0.9), (x + 0.035, y + 0.98), (x + 0.035, y + 1.22)], width=1.1, fill="white")
    c.circle((x, y + 0.74), 0.04, n=20, fill="accent", color="accent", width=0.4)
    c.text((x + 0.18, y + 1.08), "labelled carbon dioxide", pos="right")
    # the beaker
    by = 0.12
    c.polygon([(x - 0.42, by), (x + 0.42, by), (x + 0.42, by + 0.45), (x - 0.42, by + 0.45)], fill=tint("energy", 0.86), color=None)
    c.path([(x - 0.42, by + 0.72), (x - 0.42, by), (x + 0.42, by), (x + 0.42, by + 0.72)], width=1.4)
    c.path([(x, y - 0.99), (x, by + 0.52)], color=DARKLEAF, width=2.4)
    for dx in (-0.25, 0.25):
        c.spline([(x + dx, by + 0.78), (x + dx + 0.04, by + 0.86), (x + dx - 0.03, by + 0.94), (x + dx + 0.01, by + 1.02)], color="muted", width=1.0)
    c.text((x, by + 0.2), "hot alcohol")
    # the paper
    px, py, pw, ph = 3.55, 0.45, 1.66, 2.07
    c.polygon([(px, py), (px + pw, py), (px + pw, py + ph), (px, py + ph)], fill="#FBF8EF", color="ink", width=1.2)
    s = (px + pw - 0.42, py + 0.45)
    c.circle(s, 0.095, n=40, fill="ink", width=0.4)
    c.text((px + pw / 2, py + ph + 0.13), "the paper")
    lines(c, (s[0] - 0.52, s[1] + 0.02), "one|dark spot")
    bend(c, (x + 0.52, by + 0.32), (px - 0.08, py + 0.32), up=-0.08, color="accent", width=1.8)
    c.text((2.78, 0.2), "5 seconds")
