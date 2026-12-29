"""B1, Chapter 16, fig:b1-16-pure-yeast (section 1). From one cell to a vat, and back to the stored line."""

import numpy as np

from _b1_16 import FAINT, GREY, PALE, WATER, bubbles, head, oval, say, tank, w, yeast
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
PANELS = 5           # one panel for each step of mech:b1-16-scale-up
RED = tint("accent", 0.35)
BASE = 0.80
PITCH = W / 5


def crowd(c, x0, x1, y0, y1, n, s, name, fill=RED):
    rs = sh.rng("b1-16", name)
    done = []
    for _ in range(4000):
        if len(done) == n:
            break
        x, y = rs.uniform(x0, x1), rs.uniform(y0, y1)
        if all(np.hypot(x - a, y - b) > 1.05 * s for a, b in done):
            done.append((x, y))
            yeast(c, x, y, s, float(rs.uniform(0, 180)), False, fill=fill, width=0.5)


@figure("b1-16-pure-yeast", size=(W, H), aspect="equal",
        alt="Five panels. 1: a drop with one oval cell in the accent colour, and four grey cells left outside. 2: a flask with some cells and a small tube, the "
            "store. 3: a closed vessel with a stirrer and air bubbles. 4: a tall vat with many cells and rising gas. 5: a second vat. A long arrow runs from the "
            "last panel back to the store.")
def strip(c):
    c.view(0, W, 0, H)
    xs = [PITCH * (k + 0.5) for k in range(5)]
    for k, (x, name) in enumerate(zip(xs, ("one cell", "flask, store", "more cells", "vat", "next vat"))):
        head(c, x - 0.42, H - 0.12, str(k + 1))
        say(c, x + 0.06, H - 0.12, name)
    # 1
    x = xs[0]
    c.polygon(oval(x + 0.05, 1.50, 0.26, 0.24), fill=WATER, color="ink", width=0.9)
    yeast(c, x + 0.05, 1.50, 0.19, 20, True, fill="accent")
    for a, b, t in ((-0.34, 1.05, 10), (-0.12, 0.96, 70), (0.12, 1.02, 130), (0.33, 0.95, 30)):
        yeast(c, x + a, b, 0.17, t, False, fill=GREY)
    # 2
    x = xs[1] - 0.10
    f = np.array([(-0.08, 0.95), (-0.08, 0.60), (-0.34, 0.04), (-0.30, 0.0), (0.30, 0.0), (0.34, 0.04), (0.08, 0.60), (0.08, 0.95)]) + [x, BASE]
    c.polygon(f, fill="white", color=None)
    c.polygon(np.array([(-0.22, 0.26), (-0.32, 0.04), (0.32, 0.04), (0.22, 0.26)]) + [x, BASE], fill=WATER, color=None)
    crowd(c, x - 0.22, x + 0.22, BASE + 0.08, BASE + 0.22, 7, 0.09, "y2")
    c.path(f, color="ink", width=1.0)
    s = xs[1] + 0.38
    c.rounded_rect(s - 0.07, BASE, s + 0.07, BASE + 0.44, 0.05, fill="white", color="ink", width=1.0)
    c.polygon([(s - 0.09, BASE + 0.40), (s + 0.09, BASE + 0.40), (s + 0.09, BASE + 0.50), (s - 0.09, BASE + 0.50)], fill=GREY, color="ink", width=0.8)
    crowd(c, s - 0.03, s + 0.03, BASE + 0.06, BASE + 0.32, 3, 0.08, "y2b")
    # 3
    x = xs[2]
    tank(c, x - 0.30, BASE, x + 0.30, BASE + 1.00, 0.78)
    crowd(c, x - 0.22, x + 0.22, BASE + 0.10, BASE + 0.70, 14, 0.09, "y3")
    bubbles(c, x - 0.22, x + 0.22, BASE + 0.08, BASE + 0.72, 12, "b3", 0.02)
    c.path([(x, BASE + 1.10), (x, BASE + 0.24)], color="ink", width=1.3)
    c.path([(x - 0.14, BASE + 0.24), (x + 0.14, BASE + 0.24)], color="ink", width=2.4)
    # 4, 5
    for x, n, name in ((xs[3], 46, "y4"), (xs[4], 14, "y5")):
        tank(c, x - 0.38, BASE, x + 0.38, BASE + 1.18, 0.82)
        crowd(c, x - 0.30, x + 0.30, BASE + 0.10, BASE + 0.90, n, 0.09, name)
        bubbles(c, x - 0.28, x + 0.28, BASE + 0.98, BASE + 1.10, 6, name + "b", 0.02)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4)):
        ya = 1.50 if a == 0 else BASE + 0.62
        lo = {0: xs[0] + 0.34, 1: xs[1] + 0.06, 2: xs[2] + 0.33, 3: xs[3] + 0.41}[a]
        hi = {0: xs[1] - 0.24, 1: xs[2] - 0.33, 2: xs[3] - 0.41, 3: xs[4] - 0.41}[a]
        c.arrow((lo, ya), (hi, ya), color="ink", width=1.3)
    c.path([(xs[4], BASE - 0.06), (xs[4], 0.46), (s, 0.46)], color="accent", width=1.4)
    c.arrow((s, 0.46), (s, BASE - 0.05), color="accent", width=1.4)
    say(c, (xs[4] + s) / 2, 0.22, "after some rounds: back to the stored line")
