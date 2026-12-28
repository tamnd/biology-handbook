"""F12, Chapter 5, fig:f12-05-darwin-tips. Four seedlings of canary grass with light from the left, after the trial of Charles and Francis Darwin (1880).

The first leaf of a grass comes up inside a closed sheath, so the shoot is a smooth finger. Our own drawing."""

import numpy as np
from _f12_05 import SOIL, crumbs, curve, light, tint, w

from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = 1.26, 1.85
SHOOT = tint("#A9BC55", 0.45)
FOIL = tint("#7F8790", 0.35)
GROUND = 0.34
BENT = [(0.86, GROUND - 0.10), (0.86, 0.70), (0.83, 0.95), (0.71, 1.14), (0.51, 1.25)]
UP = [(0.80, GROUND - 0.10), (0.80, 0.65), (0.80, 1.0), (0.80, 1.38)]
NEAR = [(0.82, GROUND - 0.10), (0.82, 0.65), (0.805, 1.0), (0.755, 1.37)]


def finger(c, p, half, **kw):
    """A tube through the points with one round end, at the last point."""
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    u = np.concatenate([np.linspace(0, d[-1] - half, 60), d[-1] - half * (1 - np.sin(np.linspace(0, np.pi / 2, 14)[1:]))])
    q = np.stack([np.interp(u, d, p[:, 0]), np.interp(u, d, p[:, 1])], axis=1)
    left = np.clip((u - d[-1] + half) / half, 0, 1)
    c.polygon(sh.tube(q, np.maximum(half * np.sqrt(1 - left**2), 0.002)), color="ink", **kw)


def seedling(c, pts, cap=None, clear=False):
    p = curve(pts, 161)
    if cap is None or clear:
        finger(c, p, 0.058, fill=SHOOT, width=0.9)
    else:
        finger(c, p[:130], 0.058, fill=SHOOT, width=0.9)
    if cap:
        d = p[-1] - p[-4]
        finger(c, np.vstack([p[112:], p[-1] + d / np.hypot(*d) * 0.03]), 0.088, fill=cap, width=1.0, opacity=0.6 if clear else 1.0)


@figure("f12-05-darwin-tips", size=(w(1), 2.25), panels=4, cols=4,
        alt="Four panels, each with one grass seedling in soil and light from the left. Panel a, no cap: the shoot bends to the left. Panel b, foil cap: it stands upright. Panel c, clear glass cap: it bends to the left. Panel d, black glass cap: it stands nearly straight.")
def draw(*cs):
    for k, (c, words, pts, cap) in enumerate(zip(cs, ("no cap", "foil cap", "clear glass", "black glass"), (BENT, UP, BENT, NEAR),
                                                 (None, FOIL, tint("#2493B8", 0.70), "#26262B"), strict=True)):
        c.view(0, W, 0, H)
        c.polygon([(0.05, 0.05), (W - 0.05, 0.05), (W - 0.05, GROUND), (0.05, GROUND)], fill=SOIL, color=None)
        for x, y, r in crumbs(W / 2, 0.05, W - 0.12, W - 0.12, GROUND - 0.06, k, r=(0.015, 0.03), gap=0.03, tries=1500):
            c.polygon(sh.blob(r, r, rough=0.1, rs=sh.rng("s", k), n=9) + [x, y], fill=tint("#6B4A2F", 0.40), color=None)
        seedling(c, pts, cap, clear=k == 2)
        c.path([(0.05, GROUND), (W - 0.05, GROUND)], color="ink", width=1.0)
        light(c, 0.03, 1.66, n=4, gap=0.27, length=0.34, tilt=-0.03, width=2.0)
        c.caption = words
