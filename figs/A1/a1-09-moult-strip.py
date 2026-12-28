"""A1, Chapter 9, fig:a1-09-moult-strip (section 2). The moult of a roundworm in four steps, cut along the head end. One unit is one inch."""

import numpy as np

from _a1_09 import SHADE, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.1
LEFT = -1.25


def profile(tip, half, n=44):
    """The outline of a head end that points to the right, from the lower left round the tip to the upper left."""
    u = np.linspace(0, 1, n)
    x = tip - 0.95 * u**1.7
    r = half * np.clip(1 - (1 - u) ** 2.6, 0, 1) ** 0.5
    top = np.vstack([np.stack([x, r], axis=1), [(LEFT, half)]])
    return np.vstack([(top * (1, -1))[::-1], top[1:]])


def body(c, tip, half=0.27):
    """The living worm: skin cells round a pale inside, with the gut."""
    p, q = profile(tip, half), profile(tip - 0.075, half - 0.075)
    c.polygon(p, fill=SHADE, color=None)
    c.polygon(q, fill="white", color=None)
    c.path(q, color="ink", width=0.5)
    f = sh.resample(p, n=34)
    g = sh.resample(q, n=34)
    for a, b in list(zip(f, g, strict=True))[1:-1]:
        c.segment(a, b, color="ink", width=0.4)
    c.path(p, color="ink", width=0.4)
    for v in (0.045, -0.045):
        c.path([(LEFT, v), (tip - 0.16, v), (tip - 0.03, v * 0.3)], color="muted", width=0.8)
    return p


@figure("a1-09-moult-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels show the head end of a roundworm in a row of steps. Quiet: one thick line, the old cuticle, lies on the skin cells. Loosening: the old cuticle "
            "stands away from the body, and a new thin line lies below it on the cells. Breaking: the old cuticle has an opening at the head, and a curved arrow shows that the worm turns. "
            "Leaving: the head of the worm has come out of the empty tube, and an arrow points forward.")
def moult(a, b, d, e):
    for c in (a, b, d, e):
        c.view(LEFT, 1.28, -0.56, 0.66)
    p = body(a, 0.80)
    c = a
    c.path(sh.offset(p, 0.0), color="ink", width=2.6)
    say(c, 0.30, 0.54, "old cuticle", pos="right")
    c.path([(0.28, 0.54), (0.02, 0.50), (-0.16, 0.30)], color="ink", width=0.6)
    say(c, 0.30, -0.45, "skin cells", pos="right")
    c.path([(0.28, -0.45), (0.06, -0.42), (-0.12, -0.235)], color="ink", width=0.6)
    a.caption = "quiet"
    p = body(b, 0.72)
    b.path(p, color="accent", width=1.6)
    b.path(profile(0.88, 0.39), color="ink", width=2.6)
    say(b, 0.36, -0.46, "new cuticle", pos="right", color="accent")
    b.path([(0.34, -0.45), (0.14, -0.40), (-0.10, -0.275)], color="accent", width=0.6)
    b.caption = "loosening"
    old = profile(0.88, 0.39)
    p = body(d, 0.76)
    d.path(p, color="accent", width=1.6)
    k = len(old)
    d.path(old[: k // 2 - 13], color="ink", width=2.6)
    d.path(old[k // 2 + 14:], color="ink", width=2.6)
    t = np.radians(np.linspace(-62, 62, 24))
    d.path(np.stack([0.86 + 0.20 * np.cos(t), 0.36 * np.sin(t)], axis=1), color="accent", width=1.6, arrow="->")
    d.caption = "breaking"
    p = body(e, 1.0)
    e.path(p, color="accent", width=1.6)
    tube = profile(0.88, 0.39) - (0.62, 0)
    tube = np.vstack([[(LEFT, -0.39)], tube[1:-1], [(LEFT, 0.39)]])
    tube = tube[tube[:, 0] >= LEFT]
    e.path(tube[: len(tube) // 2 - 15], color="ink", width=2.6)
    e.path(tube[len(tube) // 2 + 16:], color="ink", width=2.6)
    e.arrow((0.45, 0.50), (1.10, 0.50), color="accent", width=1.8)
    e.caption = "leaving"
