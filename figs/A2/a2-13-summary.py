"""A2, Chapter 13, fig:a2-13-summary (summary.md). Cut, take in, push. Not to scale."""

import numpy as np

from _a2_13 import BLOOD, GUT, LINING, MEAT, SLIME, curve, nervecell, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.4
ACID = tint("accent", 0.72)


@figure("a2-13-summary", size=(W, H), aspect="equal",
        alt="Three panels. Cut: a stomach with acid and a layer of slime on its wall. Take in: a villus with an arrow for sugar into a blood vessel that leads to the "
            "liver, and an arrow for fat into a lymph vessel. Push: a piece of gut with a lump, narrow behind it and wide in front, with nerve cells in the wall.")
def summary(c):
    c.view(0, W, 0, H)
    # cut
    out = sh.spline([(0.62, 1.92), (0.60, 1.60), (0.78, 1.74), (1.10, 1.78), (1.38, 1.50), (1.38, 1.04), (1.06, 0.62), (0.60, 0.50), (0.14, 0.62), (0.14, 0.82), (0.46, 0.84), (0.50, 1.10), (0.40, 1.50), (0.38, 1.92)], 14, closed=True)
    c.polygon(out, fill=GUT, color="ink", width=1.1)
    c.polygon([(0.30, 1.86), (0.72, 1.86), (0.72, 2.0), (0.30, 2.0)], fill="white", color=None)
    c.polygon([(0.0, 0.5), (0.18, 0.5), (0.18, 0.95), (0.0, 0.95)], fill="white", color=None)
    m = np.array([0.90, 1.10])

    def bag(f, g=0.0):
        return sh.spline(m + np.array([(-0.30, 0.42), (0.06, 0.56), (0.36, 0.34), (0.38, -0.06), (0.14, -0.40), (-0.22, -0.48), (-0.30, -0.22), (-0.26, 0.10)]) * f, 14, closed=True)

    c.polygon(bag(1.0), fill=SLIME, color="ink", width=0.7)
    c.polygon(bag(0.76), fill=ACID, color=None)
    say(c, 0.90, 1.12, "acid")
    say(c, 1.32, 0.42, "slime")
    c.path([(1.28, 0.52), (1.10, 0.80)], color="ink", width=0.6)
    # take in
    x = 2.62
    v = sh.spline([(x - 0.46, 0.34), (x - 0.34, 0.60), (x - 0.33, 1.30), (x - 0.24, 1.76), (x, 1.92), (x + 0.24, 1.76), (x + 0.33, 1.30), (x + 0.34, 0.60), (x + 0.46, 0.34)], 14)
    c.polygon(v, fill=LINING, color=None)
    c.path(v, color="ink", width=1.2)
    loop = curve([(x - 0.20, 0.34), (x - 0.20, 1.10), (x - 0.16, 1.58), (x, 1.72), (x + 0.16, 1.58), (x + 0.20, 1.10), (x + 0.20, 0.34)], 90)
    c.path(loop, color="ink", width=7.0)
    c.path(loop, color=BLOOD, width=5.4)
    c.path([(x, 0.34), (x, 1.42)], color="ink", width=7.0)
    c.path([(x, 0.34), (x, 1.42)], color="white", width=5.4)
    c.arrow((x - 0.72, 1.30), (x - 0.22, 1.18), width=1.6, color="accent")
    c.arrow((x + 0.72, 1.30), (x + 0.03, 1.10), width=1.6)
    say(c, x - 0.74, 1.50, "sugar")
    say(c, x + 0.68, 1.50, "fat")
    c.arrow((x - 0.20, 0.42), (x - 0.62, 0.22), width=1.4)
    say(c, x - 0.60, 0.10, "to the liver", pos="right")
    # push
    x0, x1, y = 3.78, W - 0.05, 1.18
    q = np.linspace(x0, x1, 120)
    k = 4.42

    def r(z):
        return 0.20 + 0.12 * np.exp(-((z - k) / 0.24) ** 2) - 0.15 * np.exp(-((z - 4.06) / 0.16) ** 2) + 0.12 * np.exp(-((z - 4.86) / 0.24) ** 2)

    c.polygon(np.vstack([np.stack([q, y + r(q)], 1), np.stack([q, y - r(q)], 1)[::-1]]), fill=LINING, color=None)
    for s in (-1, 1):
        inn, far = np.stack([q, y + s * r(q)], 1), np.stack([q, y + s * (r(q) + 0.18)], 1)
        c.polygon(np.vstack([inn, far[::-1]]), fill=GUT, color=None)
        c.path(inn, color="ink", width=1.1)
        c.path(far, color="ink", width=1.1)
        for z in np.linspace(x0 + 0.10, x1 - 0.10, 8):
            nervecell(c, z, y + s * (r(z) + 0.09), r=0.034)
    c.polygon(oval(k, y, 0.23, 0.21), fill=MEAT, color="ink", width=1.0)
    c.arrow((k + 0.28, y), (k + 0.68, y), width=1.5, color="accent")
    for xx, word in ((0.76, "cut"), (2.62, "take in"), (4.52, "push")):
        c.text((xx, 2.24), r"\strut\textbf{" + word + "}")
