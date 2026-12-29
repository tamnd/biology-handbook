"""G2, Chapter 3, fig:g2-03-gradient. A salt gradient forms in the cell of a centrifuge and DNA stops where it floats."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, SALT, head, helix, inch, lead, lines, say, tint  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 2.3, 0.86


def sector(c, x, y):
    c.polygon([(x, y + H / 2 - 0.05), (x + W, y + H / 2), (x + W, y - H / 2), (x, y - H / 2 + 0.05)], fill=tint(SALT, 0.93), color="ink", width=1.0, layer=BACK)


def ions(c, x, y, rng, steep):
    pts = []
    while len(pts) < 420:
        u, v = rng.uniform(0.03, 0.97), rng.uniform(-0.44, 0.44)
        if rng.random() < 0.5 + steep * (u - 0.5):
            pts.append((x + W * u, y + H * v * 0.95))
    c.stipple(pts, 0.02, color=tint(SALT, 0.25))


def thread(c, x, y, rng, color, long=0.2):
    t = np.linspace(0, 1, 7)
    a = rng.uniform(0, np.pi)
    d = np.array([np.cos(a), np.sin(a)])
    n = np.array([-d[1], d[0]])
    pts = np.array([x, y]) + ((t - 0.5) * long)[:, None] * d + (0.022 * np.sin(t * 9 + rng.uniform(0, 6)))[:, None] * n
    c.spline(pts, color=color, width=1.3)


@figure(
    "g2-03-gradient",
    size=(5.3, 3.4),
    alt=(
        "Three drawings. At the start, salt and pieces of DNA are spread evenly through the cell of a centrifuge. After "
        "20 hours at 44,770 turns per minute the salt is denser at the outer end, light DNA has gathered in one narrow "
        "band and heavy DNA in another band farther out. Below, a scale of density has light DNA at 1.710, hybrid DNA "
        "at 1.717 and heavy DNA at 1.724 grams per cubic centimetre."
    ))
def gradient(c):
    inch(c)
    rng = np.random.default_rng(3)
    for x, steep, words in ((0, 0.0, "at the start"), (2.9, 0.95, "after 20 hours")):
        sector(c, x, 0)
        ions(c, x, 0, rng, steep)
        head(c, x + W / 2, 0.6, words)
    for k in range(26):
        thread(c, rng.uniform(0.16, W - 0.16), rng.uniform(-0.27, 0.27), rng, OLD if k % 2 else NEW)
    for u, col in ((0.36, NEW), (0.62, OLD)):
        for v in np.linspace(-0.32, 0.32, 12):
            thread(c, 2.9 + W * u + rng.normal(scale=0.012), v, rng, col, 0.13)
    c.arrow((2.4, 0), (2.8, 0), color="muted", width=1.4)
    c.arrow((0.3, -0.58), (2.0, -0.58), color="ink", width=1.0)
    say(c, 1.15, -0.72, "away from the axis")
    c.arrow((3.2, -0.58), (4.9, -0.58), color=SALT, width=1.4)
    say(c, 4.05, -0.72, "more salt, denser")
    # the scale of density
    x0, x1, y = 0.75, 4.55, -2.05
    c.segment((0.15, y), (5.15, y), width=1.0)
    for x, words, top, bottom, name in (
        (x0, "1.710", "n", "n", "both strands light"),
        ((x0 + x1) / 2, "1.717", "o", "n", "one of each"),
        (x1, "1.724", "o", "o", "both strands heavy"),
    ):
        c.segment((x, y - 0.05), (x, y + 0.05), width=1.0)
        c.text((x, y - 0.17), words)
        helix(c, x, y + 0.24, 0.8, top, bottom, 0.13)
        say(c, x, y + 0.52, name)
    say(c, (x0 + x1) / 2, y - 0.4, "density (g/cm$^3$)")
    c.path([(2.9 + W * 0.36, -0.86), (2.9 + W * 0.36, -1.0), (x0, -1.22), (x0, -1.36)], color="muted", width=0.7, dash="dashed")
    c.path([(2.9 + W * 0.62, -0.86), (2.9 + W * 0.62, -1.0), (x1, -1.22), (x1, -1.36)], color="muted", width=0.7, dash="dashed")
