"""L5, Chapter 3, fig:l5-03-good-and-bad (05-one-that-can-be-named.md). The same weed taken badly and taken well."""

import numpy as np

from _l5_03 import CODE, LEAF, bleaf, curve_leaf, fruit, head_side, line, oval, put, ruler, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.85
FRAMES = [(0.02, 2.56), (2.73, W - 0.02)]
Y0, Y1 = 0.30, H - 0.03


def inside(p, x0, x1):
    p = np.asarray(p, float).copy()
    p[:, 0] = np.clip(p[:, 0], x0, x1)
    p[:, 1] = np.clip(p[:, 1], Y0, Y1)
    return p


@figure("l5-03-good-and-bad", size=(W, H), aspect="equal",
        alt="Two frames of the same weed. Left frame: the flower is a white patch without an edge, far from the middle of the frame, among sharp dark leaves of other plants. "
            "Right frame: the same weed fills the frame against a plain pale sheet, with toothed leaves of three leaflets, a flower head from the side, a dark fruit with two "
            "hooks, and a ruler.")
def good_and_bad(c):
    c.view(0, W, 0, H)
    a0, a1 = FRAMES[0]
    c.polygon([(a0, Y0), (a1, Y0), (a1, Y1), (a0, Y1)], fill=tint("ink", 0.50), color=None)
    rng = np.random.default_rng(5)
    for i in range(30):
        x, y = a0 + (a1 - a0) * ((i % 6) + rng.uniform(0.05, 0.95)) / 6, Y0 + (Y1 - Y0) * ((i // 6) + rng.uniform(0.05, 0.95)) / 5
        t, long = rng.uniform(0, 2 * np.pi), rng.uniform(0.55, 0.90)
        d = np.array([np.cos(t), np.sin(t)]) * long / 2
        a, b = np.array([x, y]) - d, np.array([x, y]) + d
        c.polygon(inside(curve_leaf(a, b, long * 0.42), a0, a1), fill=tint("ink", rng.uniform(0.30, 0.62)), color="ink", width=0.7)
        ends = inside([a, b], a0, a1)
        if np.allclose(ends, [a, b]):
            c.path([tuple(a), tuple(b)], color="ink", width=0.5)
    blot = oval(0, 0, 1.0, 0.84)
    for g, v in zip(np.linspace(1.0, 0.45, 11), np.linspace(0.50, 1.0, 11), strict=True):
        c.polygon(put(0.62, 2.08, 0.46 * g, 25)(blot), fill=tint("ink", v), color=None)
    c.polygon([(a0, Y0), (a1, Y0), (a1, Y1), (a0, Y1)], fill=None, color="ink", width=1.6)
    say(c, (a0 + a1) / 2, 0.12, "a white thing")
    b0, b1 = FRAMES[1]
    c.polygon([(b0, Y0), (b1, Y0), (b1, Y1), (b0, Y1)], fill=tint("muted", 0.93), color="ink", width=1.6)
    x = b0 + 1.05
    line(c, (x, Y0 + 0.02), (x + 0.02, 0.95), (x, 1.55), (x + 0.06, 2.02), width=3.0)
    for m in (1, -1):
        bleaf(c, (x + 0.01, 0.92), 1.02, -70 * m, 1.0, LEAF, True)
    line(c, (x, 1.40), (x + 0.32, 1.72), (x + 0.56, 1.86), width=1.8)
    fruit(c, (x + 0.56, 1.86), 0.66, -40, 1.2)
    head_side(c, x + 0.06, 2.24, 0.40, 1.1, stalk=0.2)
    ruler(c, b1 - 0.24, Y0 + 0.14, 2.2, 0.15, 6)
    say(c, (b0 + b1) / 2, 0.12, r"\textit{Bidens pilosa}")
