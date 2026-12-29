"""B1, Chapter 13, fig:b1-13-opening-plate (index.md). Night in a shallow bay: a bobtail squid with its lamp."""

import numpy as np

from _b1_13 import SHADE, lead, oval, say, squid, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
NIGHT = tint("ink", 0.70)
RAY = tint("ink", 0.79)
SAND = tint("muted", 0.78)


@figure("b1-13-opening-plate", size=(W, H), aspect="equal",
        alt="A night scene in shallow sea water. A small round squid with short arms, a large eye and a round fin swims above pale rippled sand. Moonlight falls in "
            "slanting bands. A cone of pale light points from the underside of the squid to the sand. A second squid lies half buried in the sand.")
def plate(c):
    c.view(0, W, 0, H)
    a, b = 0.02, W - 0.02
    c.polygon([(a, 0.02), (b, 0.02), (b, H - 0.02), (a, H - 0.02)], fill=NIGHT, color=None)
    for x, d in ((0.55, 0.34), (1.50, 0.22), (2.30, 0.42), (3.55, 0.26), (4.35, 0.44)):
        c.polygon([(x, H - 0.16), (x + d, H - 0.16), (x + d * 1.25 - 0.62, 0.72), (x - 0.70, 0.72)] if x - 0.70 > a else [(x, H - 0.16), (x + d, H - 0.16), (x + d * 1.25 - 0.45, 0.72), (a, 0.72), (a, 1.0)], fill=RAY, color=None)
    t = np.linspace(a, b, 90)
    top = H - 0.17 + 0.030 * np.sin(t * 5.2) + 0.015 * np.sin(t * 11.0 + 1)
    c.polygon(np.vstack([np.stack([t, top], axis=1), [(b, H - 0.02), (a, H - 0.02)]]), fill="white", color=None)
    c.path(np.stack([t, top], axis=1), color="ink", width=0.9)
    x, y, s = 2.95, 2.13, 1.75
    # the lamp and its light
    sand = 0.74 + 0.035 * np.sin(t * 3.1 + 0.6)
    c.polygon([(x - 0.42, y - 0.30), (x - 0.02, y - 0.30), (x + 0.50, 0.70), (x - 0.98, 0.70)], fill=SHADE, color=None)
    c.polygon([(x - 0.36, y - 0.30), (x - 0.08, y - 0.30), (x + 0.18, 0.70), (x - 0.64, 0.70)], fill=tint("accent", 0.92), color=None)
    # the second squid, half in the sand
    squid(c, 0.98, 0.78, 0.92, fill=tint("accent", 0.66), angle=12)
    c.polygon(np.vstack([np.stack([t, sand], axis=1), [(b, 0.02), (a, 0.02)]]), fill=SAND, color=None)
    c.path(np.stack([t, sand], axis=1), color="ink", width=0.9)
    c.polygon(oval(x - 0.23, 0.63, 0.66, 0.075), fill=tint("accent", 0.90), color=None)
    for yy, ph in ((0.50, 0.0), (0.34, 1.4), (0.18, 2.5)):
        for k in range(5):
            u = np.linspace(0, 0.72, 20)
            c.path(np.stack([0.20 + ph * 0.12 + k * 1.0 + u, yy + 0.022 * np.sin(u * 8 + ph + k)], axis=1), color=tint("ink", 0.55), width=0.8)
    rs = sh.rng("b1-13", "sand")
    for _ in range(70):
        c.circle((rs.uniform(0.1, W - 0.1), rs.uniform(0.06, 0.62)), rs.uniform(0.006, 0.013), fill=tint("ink", 0.50), color=None)
    squid(c, x, y, s)
    c.polygon(oval(x - 0.22, y - 0.325, 0.17, 0.040), fill="white", color="accent", width=1.2)
    say(c, 0.92, 2.72, "moonlight")
    say(c, 4.42, 1.30, "light of the squid")
    lead(c, (3.82, 1.30), (3.02, 1.30))
    say(c, 1.16, 1.42, "squid in the sand")
    lead(c, (1.13, 1.31), (1.10, 1.06))
