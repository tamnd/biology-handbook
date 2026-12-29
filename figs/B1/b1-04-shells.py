"""B1, Chapter 4, fig:b1-04-shells (section 1). How food flows to a round cell, in the four steps of the mechanism."""

import numpy as np

from _b1_04 import CODE, ball, dots, say, scatter, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

PANELS = 4
W, H = w(1), 3.58
A, B = 1.28, 0.72          # half the width and half the height of a panel
R = 0.20


def sea(seed, n=60):
    rng = np.random.default_rng(seed)
    pts = scatter(rng, n, (-A, A, -B, B), lambda u, v: rng.random() < 1 - (R + 0.03) / max(np.hypot(u, v), R + 0.03), 0.10)
    return pts


def walk(rng, p, q, n=9, rough=0.075):
    t = np.linspace(0, 1, n)[:, None]
    pts = np.asarray(p) * (1 - t) + np.asarray(q) * t
    pts[1:-1] += rng.normal(0, rough, (n - 2, 2))
    return pts


@figure("b1-04-shells", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a round cell among dots, with few dots near it. Panel b: the same cell, with zigzag paths of three molecules and thick "
            "arrows that point inwards from four sides. Panel c: two dashed circles around the cell, each crossed by the same four arrows. Panel d: a curve of "
            "the concentration against the distance from the centre in cell radii, from 1 to 10. It starts at zero, reaches one half at 2 and nine tenths at 10.")
def shells(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-A, A, -B, B)
    dots(a, sea(3))
    ball(a, 0, 0, R)
    a.caption = "few molecules near the cell"
    rng = np.random.default_rng(8)
    dirs = [np.array([np.cos(t), np.sin(t)]) for t in np.radians((35, 145, 215, 325))]
    far = [p for p in sea(5, 34) if all(np.hypot(*(p - u * np.clip(p @ u, 0.2, 0.8))) > 0.11 for u in dirs) and abs(p[1]) > 0.12]
    dots(b, far)
    for p, q in (((1.2, 0.02), (0.30, 0.02)), ((-1.2, -0.02), (-0.75, 0.06)), ((0.10, 0.70), (-0.05, 0.33))):
        z = walk(rng, p, q, 6, 0.045) if abs(p[0]) < 0.5 else walk(rng, p, q)
        b.path(z, color="accent", width=0.8)
        dots(b, [z[-1]], 1.7)
    for u in dirs:
        b.arrow(u * 0.80, u * 0.30, color="ink", width=1.9)
    ball(b, 0, 0, R)
    b.caption = "wandering adds up to a flow"
    for r in (0.38, 0.64):
        d.circle((0, 0), r, color="ink", width=0.9, dash="dashed")
    for u in dirs:
        d.arrow(u * 0.86, u * 0.25, color="ink", width=1.9)
    ball(d, 0, 0, R)
    d.caption = "the same flow through each shell"
    f = ph.Frame(e, (0, 10), (0, 1), box=(-0.88, -0.34, 1.02, 0.52))
    f.axes(x="", y="", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1], yticklabels=["0", "c/2", "c"], grid=True, over=0.12)
    f.curve(lambda r: 1 - 1 / r, 1, 10, color="accent", width=1.6)
    e.point(f(2, 0.5), color="accent", r=2.2)
    e.point(f(10, 0.9), color="accent", r=2.2)
    say(e, 0.07, -0.64, "distance from the centre, in radii")
    e.caption = "the concentration rises steeply, then gently"
