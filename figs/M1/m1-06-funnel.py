"""M1, Chapter 6, fig:m1-06-funnel (section 6). Two pictures of the energy of a chain against its shape: one hole in a flat plain, and a slope with bumps. Drawn freely."""

import numpy as np

from _m1_06 import beads, head, hexagon, inch, say, w, wander
from bhb.figlib import figure, tint

W, H = w(1), 3.0


def ball(c, x, y):
    c.circle((x, y), 0.055, fill="ink", color="white", width=0.6)


@figure("m1-06-funnel", size=(W, H), aspect="equal",
        alt="Two curves of energy. Left, a flat plain with one narrow hole in the middle: a dot on the plain has arrows to both sides and nothing shows it the way to the hole. Right, a wide funnel with "
            "small bumps on its walls: an open chain lies above its rim, a half closed chain beside its wall, and a folded chain at its lowest point. An arrow leads down along the wall.")
def funnel(c):
    inch(c)
    c.view(0, W, 0, H)
    m, x0, x1, top, low = 1.24, 0.30, 2.18, 2.12, 0.42
    head(c, m, H - 0.12, "a plain with one hole")
    pts = [(x0, top), (m - 0.10, top), (m - 0.05, top - 0.10), (m - 0.045, low + 0.06), (m, low), (m + 0.045, low + 0.06), (m + 0.05, top - 0.10), (m + 0.10, top), (x1, top)]
    c.path(pts, color="ink", width=1.8)
    ball(c, 0.72, top + 0.07)
    c.arrow((0.82, top + 0.16), (1.06, top + 0.16), width=1.0)
    c.arrow((0.62, top + 0.16), (0.38, top + 0.16), width=1.0)
    beads(c, hexagon((m + 0.52, low + 0.34), 0.105), 0.036, width=1.2)
    c.arrow((0.10, low), (0.10, top + 0.40), width=0.8)
    say(c, 0.02, top + 0.55, "energy", pos="right")
    # the funnel
    m, r = 3.98, 1.22
    u = np.linspace(-1, 1, 400)
    y = low + (top - low) * (np.abs(u) ** 1.15) + 0.055 * np.sin(np.abs(u) * 30) * np.clip(np.abs(u) * 3, 0, 1) * np.clip((1 - np.abs(u)) * 6, 0, 1)
    c.polygon([(m + r * a, b) for a, b in zip(u, y, strict=True)], fill=tint("ink", 0.94), color=None)
    c.path([(m + r * a, b) for a, b in zip(u, y, strict=True)], color="ink", width=1.8)
    head(c, m, H - 0.12, "a slope with bumps")
    beads(c, wander((m + 0.02, top + 0.33), 0.105, 5, bend=0.9, box=(10.0, 4.0)), 0.036, width=1.2)
    p = hexagon((0, 0), 0.105)[:13]
    for a in np.radians((60, 90, 120, 150, 180, 200)):
        p = np.vstack([p, p[-1] + 0.105 * np.array([np.cos(a), np.sin(a)])])
    beads(c, p + [m + 0.02, 1.36], 0.036, width=1.2)
    beads(c, hexagon((m, 0.84), 0.093), 0.033, width=1.2)
    at = lambda a: (m + r * a - 0.12, low + (top - low) * abs(a) ** 1.15 - 0.08)      # noqa: E731
    c.arrow(at(-0.92), at(-0.35), width=1.2)
