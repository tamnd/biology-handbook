"""E4, Chapter 6, fig:e4-06-pond-on-the-ice (03-green-ponds-on-the-ice.md). A pond on ice today and a guess for the snowball.

Left after the description of the ponds of the McMurdo Ice Shelf by Husain and co-workers (2025), right after the ideas of Hoffman
(2016) and Hoffman and co-workers (2017). Sketches; the depths are not to scale."""

import numpy as np

from _e4_06 import CLEAR, CODE, SEA, curve, lead, person, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
MAT = tint("series3", 0.25)


def pond(c, x, y, half, dep, mat=0.06, dash="solid"):
    """A pond with a level surface at y and a mat on its floor."""
    u = np.linspace(-1, 1, 40)
    bowl = np.stack([x + half * u, y - dep * (1 - u ** 2) ** 0.7], axis=1)
    c.polygon(bowl, fill=CLEAR, color=None)
    low = bowl[4:-4]
    inner = low + np.array([0, 1]) * (mat * (1 + 0.35 * np.sin(17 * u[4:-4])))[:, None]
    c.polygon(np.concatenate([low, inner[::-1]]), fill=MAT, color="ink", width=0.5)
    c.path(bowl, color="ink", width=0.8, dash=dash)
    c.segment((x - half, y), (x + half, y), color="water", width=1.2)


@figure("e4-06-pond-on-the-ice", size=(W, H), aspect="equal",
        alt="Two sections through ice. Left, today: a pond of meltwater on floating ice, with a green mat on its floor, dark grit on the ice beside it and a person who stands at its edge."
            " Right, a guess for the snowball, drawn with dashed lines: thick ice on a dark sea, two small ponds with mats on its top, a crack in the ice, and a volcanic island with"
            " a patch of open water at its shore.")
def ponds(c):
    c.view(0, W, 0, H)
    # (a) today
    x0, x1, top, low = 0.05, 2.4, 2.02, 1.2
    c.polygon([(x0, 0.5), (x1, 0.5), (x1, low), (x0, low)], fill=SEA, color=None)
    c.polygon([(x0, low), (x1, low), (x1, top), (x0, top)], fill="white", color="ink", width=0.8)
    pond(c, 1.1, top, 0.72, 0.4, mat=0.085)
    r = sh.rng("e4-06-dust")
    for _ in range(46):
        x = r.uniform(1.9, 2.36)
        c.circle((x, top - r.uniform(0.012, 0.07)), r.uniform(0.007, 0.016), fill="ink", color=None, n=8)
    person(c, 2.06, top, 0.62)
    say(c, 0.62, 2.62, "green mat")
    lead(c, (0.62, 2.52), (0.86, 1.74))
    say(c, 1.2, 1.4, "ice")
    say(c, 1.2, 0.85, "sea")
    say(c, 1.2, 0.2, "(a)~today, Antarctica")
    # (b) a guess
    x0, x1, top, low = 2.75, 5.24, 2.02, 1.2
    c.polygon([(x0, 0.5), (x1, 0.5), (x1, 1.95), (x0, 1.95)], fill=tint("water", 0.3), color=None)
    left = [(x0, low), (3.5, low), (3.53, top), (x0, top)]
    right = [(3.6, low), (4.28, low - 0.02), (4.3, 1.5), (4.34, top), (3.62, top)]
    for p in (left, right):
        c.polygon(p, fill="white", color=None)
        c.path([*p, p[0]], color="ink", width=0.8, dash="dashed")
    pond(c, 3.08, top, 0.21, 0.16, mat=0.045, dash="dashed")
    pond(c, 3.92, top, 0.23, 0.17, mat=0.045, dash="dashed")
    isle = curve([(4.42, 0.5), (4.62, 1.3), (4.76, 1.95), (4.9, 2.45), (4.96, 2.62), (5.06, 2.62), (5.12, 2.45), (x1, 2.2)], n=8)
    c.polygon([*isle, (x1, 0.5)], fill=tint("ink", 0.55), color=None)
    c.path(isle, color="ink", width=0.8, dash="dashed")
    for q, u, v in ((0.05, 0.02, 0.09), (0.065, 0.07, 0.19), (0.085, 0.0, 0.33)):
        c.circle((5.01 + u, 2.62 + v), q, fill=tint("series2", 0.7), color="ink", width=0.5, n=24)
    say(c, 3.5, 2.62, "ponds")
    lead(c, (3.4, 2.52), (3.14, 2.06))
    lead(c, (3.62, 2.52), (3.86, 2.06))
    say(c, 4.36, 2.85, "open water")
    lead(c, (4.4, 2.75), (4.53, 2.0))
    say(c, 3.12, 1.52, "thick ice")
    say(c, 3.5, 0.85, "dark sea", color="white")
    say(c, 4.0, 0.2, "(b)~a guess for then")
