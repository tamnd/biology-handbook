"""F7, Chapter 6, fig:f7-06-hook. A hook for one protein, in three moments: load, wash, release."""

import math

import numpy as np
from _f7_06 import CODE, GREEN, PALE, SHADE, WET, blob, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 3
W, H = 5.29, 2.75
PW = 1.7


def bite(c, x, y, r=0.2, full=False, turn=0.0):
    """The protein with a pocket; the pocket looks to the left, turned by `turn` degrees. A full pocket holds a free hook."""
    t = np.radians(np.linspace(158, -158, 44) + turn)
    ring = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]
    u = np.array([math.cos(math.radians(180 + turn)), math.sin(math.radians(180 + turn))])
    n = np.array([-u[1], u[0]])
    p = np.array([x, y])
    inner = [tuple(p + 0.35 * r * u - 0.24 * r * n * s) for s in (1, -1)]
    if np.linalg.norm(np.array(inner[0]) - ring[-1]) > np.linalg.norm(np.array(inner[1]) - ring[-1]):
        inner = inner[::-1]
    c.path([*ring, *inner], closed=True, fill=tint(GREEN, 0.45), color=GREEN, width=1.1)
    if full:
        q = p + 0.62 * r * u
        c.circle(tuple(q), 0.042, fill="ink", color="ink")


def arm(c, x, y, free=0.42):
    c.segment((x, y), (x + free, y), width=1.2)
    c.circle((x + free, y), 0.042, fill="ink", color="ink")


@figure(
    "f7-06-hook",
    size=(W, H),
    alt=(
        "Three panels. In each a large bead stands at the left with three arms, and each arm ends in a small black hook. Panel 1: green proteins with a pocket sit on two hooks, and grey proteins of other shapes float past. "
        "Panel 2: the grey proteins have gone with the liquid, and the green ones still sit on the hooks. Panel 3: many free hooks are in the liquid, a green protein leaves with a free hook in its pocket, and one still sits on an arm."
    ))
def hook(c):
    inch(c, W, H)
    for k, name in enumerate(("load", "wash", "release")):
        x0 = 0.02 + k * (PW + 0.075)
        c.rounded_rect(x0, 0.32, x0 + PW, H - 0.02, 0.05, fill=WET, color="muted", width=0.8, layer=BACK)
        t = np.radians(np.linspace(-38, 38, 40))
        r, mx, my = 1.55, x0 - 1.22, 1.5
        arc = [(mx + r * math.cos(a), my + r * math.sin(a)) for a in t]
        c.polygon([(x0 + 0.01, arc[0][1]), *arc, (x0 + 0.01, arc[-1][1])], fill=PALE, color=None, layer=0)
        c.path(arc, width=1.1)
        c.text((x0 + 0.13, H - 0.17), rf"\textbf{{{k + 1}}}")
        say(c, x0 + PW / 2, 0.14, name)
        rows = (2.12, 1.5, 0.88)
        for y in rows:
            sx = mx + math.sqrt(r * r - (y - my) ** 2)
            arm(c, sx, y)
        tip = [mx + math.sqrt(r * r - (y - my) ** 2) + 0.42 for y in rows]
        if k == 0:
            bite(c, tip[0] + 0.13, rows[0])
            bite(c, tip[2] + 0.13, rows[2])
            blob(c, x0 + 1.15, 1.62, 0.16, SHADE, seed=3, bump=0.16)
            blob(c, x0 + 1.48, 1.98, 0.12, SHADE, seed=8, bump=0.2)
            blob(c, x0 + 1.42, 1.12, 0.19, SHADE, seed=5, bump=0.12)
            c.arrow((x0 + 1.6, 2.5), (x0 + 1.6, 2.2), color="water", width=1.2)
        elif k == 1:
            bite(c, tip[0] + 0.13, rows[0])
            bite(c, tip[2] + 0.13, rows[2])
            blob(c, x0 + 1.5, 0.55, 0.12, SHADE, seed=8, bump=0.2)
            for y in (2.35, 1.75, 1.15):
                c.arrow((x0 + 1.5, y), (x0 + 1.5, y - 0.36), color="water", width=1.2)
        else:
            bite(c, tip[2] + 0.13, rows[2])
            bite(c, x0 + 1.32, 1.72, full=True, turn=25)
            for p in ((0.95, 2.45), (1.3, 2.3), (1.55, 2.5), (1.55, 1.25), (1.08, 1.42), (1.35, 0.72), (0.98, 1.9), (0.62, 0.55), (0.75, 1.76)):
                c.circle((x0 + p[0], p[1]), 0.042, fill="ink", color="ink")
            c.arrow((x0 + 1.32, 1.42), (x0 + 1.32, 1.02), color="water", width=1.2)
