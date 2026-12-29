"""P1, Chapter 1, fig:p1-01-fresh-dry-ash (section 1). One kilogram of maize, dried and burned (transeau1926)."""

import math

from _p1_01 import PALE, box, head, lead, line, maize, oval, say, sh, w
from bhb.figlib import figure, tint

W, H = w(1), 3.2
G = 0.92
PARTS = [("carbon", 44.6, tint("ink", 0.45)), ("oxygen", 43.8, tint("water", 0.62)), ("hydrogen", 6.3, "white"), ("all others", 5.4, PALE)]
TALL = 2.36 / 100                            # one gram of the bar on the page
STRAW = tint("membrane", 0.55)


@figure("p1-01-fresh-dry-ash", size=(W, H), aspect="equal",
        alt="Left: three heaps with their masses. A fresh maize plant of 1,000 grams, a small bundle of dry stalks of 203 grams, and a pinch of ash of 8 grams, with "
            "arrows for drying and burning. Right: one upright bar for 100 grams of dry maize, cut into four parts from the bottom to the top: carbon 44.6, oxygen "
            "43.8, hydrogen 6.3 and all others 5.4.")
def heaps(c):
    c.view(0, W, 0, H)
    c.segment((0.06, G), (3.46, G), color="muted", width=0.8)
    maize(c, 0.70, G, 1.68)
    # the bundle
    rs = sh.rng("p1-01", "bundle")
    x = 2.02
    for k in range(11):
        u = (k - 5) / 5
        line(c, (x + 0.17 * u, G + 0.01), (x + 0.075 * u, G + 0.36), (x + 0.24 * u + rs.uniform(-0.02, 0.02), G + 0.84 - 0.10 * abs(u) + rs.uniform(-0.05, 0.05)), color=STRAW if k % 2 else tint("membrane", 0.35), width=2.4)
    c.polygon([(x - 0.12, G + 0.32), (x + 0.12, G + 0.32), (x + 0.12, G + 0.40), (x - 0.12, G + 0.40)], fill="accent", color="ink", width=0.6)
    # the ash
    x = 3.14
    c.spline([(x - 0.22, G + 0.01), (x - 0.10, G + 0.06), (x, G + 0.11), (x + 0.10, G + 0.06), (x + 0.22, G + 0.01)], fill=tint("ink", 0.55), color="ink", width=0.7)
    for k in range(7):
        c.polygon(oval(x - 0.13 + 0.045 * k, G + 0.035 + 0.02 * math.sin(2.2 * k), 0.012), fill="white", color=None)
    for a, b, word in ((1.42, 1.74, "dry"), (2.42, 2.82, "burn")):
        c.arrow((a, G + 0.30), (b, G + 0.30), color="ink", width=1.5)
        say(c, (a + b) / 2, G + 0.46, word)
    for u, m, name in ((0.70, "1,000 g", "fresh plant"), (2.02, "203 g", "dry matter"), (3.14, "8 g", "ash")):
        head(c, u, G - 0.20, m)
        say(c, u, G - 0.42, name)
    # the bar
    x0, y = 3.92, 0.24
    for name, v, fill in PARTS:
        d = v * TALL
        box(c, x0, y, x0 + 0.42, y + d, fill=fill)
        m = y + d / 2
        e = m + (0.07 if name == "all others" else -0.05 if name == "hydrogen" else 0)
        lead(c, (x0 + 0.42, m), (x0 + 0.52, e))
        say(c, x0 + 0.54, e, f"{name} {v}", pos="right")
        y += d
    say(c, 4.42, H - 0.12, "100 g of dry matter")
