"""F12, Chapter 4, fig:f12-04-two-plates (01-no-crown-on-the-plate.md). Two dinners from above, and the parts of 100 grams of each food.

The bars hold the rows of the table in the section (USDA FoodData Central). "Under 1" is drawn as the value of the source, rounded to one decimal.
"""

import numpy as np
from _f12_04 import CLAY, FAT, FIBRE, GOLD, GRAIN, GREEN, PROTEIN, SLATE, STARCH, WATER, closed, leafy, line, oval, put, rect, say, sh, tint, w

from bhb.figlib import figure

W, H = w(1), 3.55
LEFT = [("rice", (68, 28, 0.4, 3, 0.3)), ("fish", (69, 0, 0, 24, 6)), ("greens", (93, 4, 2, 1, 0.1)), ("oil", (0, 0, 0, 0, 100))]
RIGHT = [("beans", (66, 15, 9, 9, 1)), ("tortilla", (46, 38, 6, 6, 3)), ("avocado", (73, 2, 7, 2, 15)), ("tomato", (95, 3, 1, 1, 0.2))]
PARTS = [("water", WATER), ("starch, sugar", STARCH), ("fibre", FIBRE), ("protein", PROTEIN), ("fat", FAT)]


def plate(c, x, y):
    c.polygon(oval(x, y, 0.82), fill="white", color="ink", width=1.1)
    c.polygon(oval(x, y, 0.66), color=tint(SLATE, 0.45), width=0.7)


@figure("f12-04-two-plates", size=(W, H), aspect="equal",
        alt="Two plates from above, one with rice, fish and greens and a small dish of oil, one with black beans, maize tortillas, avocado and tomato. Under each plate four bars show water, starch and sugar, fibre, protein and fat in 100 grams.")
def draw(c):
    c.view(0, W, 0, H)
    y = 2.68
    # rice, fish, greens, and the oil in a dish of its own
    x = 1.12
    plate(c, x, y)
    c.polygon(closed((x - 0.60, y + 0.10), (x - 0.46, y + 0.42), (x - 0.12, y + 0.60), (x + 0.06, y + 0.32), (x - 0.02, y - 0.02), (x - 0.34, y - 0.10)), fill=GRAIN, color="ink", width=0.9)
    rs, done = sh.rng("rice", 3), []
    for _ in range(3000):
        p = np.array([rs.uniform(-0.52, 0.02), rs.uniform(-0.04, 0.52)])
        if ((p[0] + 0.25) / 0.27) ** 2 + ((p[1] - 0.22) / 0.26) ** 2 < 1 and all(np.hypot(*(p - d)) > 0.075 for d in done):
            done.append(p)
            t = rs.uniform(0, np.pi)
            d = 0.024 * np.array([np.cos(t), np.sin(t)])
            c.path([tuple(p - d + [x, y]), tuple(p + d + [x, y])], color=tint(SLATE, 0.25), width=1.2)
    q = put(x + 0.31, y + 0.22, 0.60, -52)
    fillet = closed((-0.50, 0.10), (-0.46, 0.25), (-0.10, 0.31), (0.30, 0.26), (0.50, 0.10), (0.47, -0.16), (0.10, -0.29), (-0.30, -0.25), (-0.48, -0.12))
    c.polygon(q(fillet), fill=tint(CLAY, 0.62), color=None)
    c.polygon(q(closed((-0.49, 0.10), (-0.46, 0.25), (-0.10, 0.31), (0.30, 0.26), (0.49, 0.11), (0.28, 0.14), (-0.10, 0.18), (-0.40, 0.13))), fill=tint(SLATE, 0.10), color="ink", width=0.6)
    for u in (-0.34, -0.17, 0.0, 0.17, 0.33):
        line(c, *q([(u, 0.12), (u + 0.07, 0.0), (u + 0.01, -0.17)]), color=tint(CLAY, 0.25), width=0.9)
    c.path(q(np.vstack([fillet, fillet[:1]])), color="ink", width=0.9)
    for a, b, t, s in ((-0.44, -0.22, -18, 0.46), (-0.30, -0.44, 6, 0.50), (0.44, -0.30, 160, 0.48), (-0.24, -0.24, -8, 0.50), (0.36, -0.46, 150, 0.36)):
        leafy(c, x + a, y + b, s, t, tint(GREEN, 0.25 + 0.2 * (s > 0.47)))
    c.polygon(oval(x + 1.10, y - 0.50, 0.21), fill="white", color="ink", width=1.0)
    c.polygon(oval(x + 1.10, y - 0.50, 0.145), fill=tint(GOLD, 0.35), color="ink", width=0.6)
    # beans, tortillas, avocado, tomato
    x = 4.12
    plate(c, x, y)
    for k, (a, b) in enumerate(((-0.40, 0.28), (-0.30, 0.20), (-0.20, 0.12))):
        c.polygon(oval(x + a, y + b, 0.33), fill=tint(GOLD, 0.62), color="ink", width=0.8)
        for m in range(7):
            t = 2.4 * m + k
            c.polygon(oval(x + a + 0.055 * m * np.cos(t) * 0.8, y + b + 0.055 * m * np.sin(t) * 0.8, 0.022, 0.016, 12), fill=tint("#A9762B", 0.35), color=None)
    rs, done = sh.rng("beans", 2), []
    for _ in range(5000):
        p = np.array([rs.uniform(-0.62, 0.20), rs.uniform(-0.62, -0.14)])
        if ((p[0] + 0.16) / 0.38) ** 2 + ((p[1] + 0.38) / 0.24) ** 2 < 1 and all(np.hypot(*(p - d)) > 0.088 for d in done):
            done.append(p)
    for p in done:
        b = put(x + p[0], y + p[1], 0.115, rs.uniform(0, 180))
        c.polygon(b(closed((-0.5, 0.0), (-0.3, 0.30), (0.0, 0.26), (0.3, 0.30), (0.5, 0.0), (0.25, -0.33), (-0.25, -0.33), n=5)), fill="#3A3338", color="white", width=0.4)
        c.path(b([(-0.10, 0.20), (0.10, 0.20)]), color="white", width=0.9)
    q = put(x + 0.36, y + 0.32, 0.60, -35)
    pear = closed((0.0, 0.50), (0.15, 0.40), (0.26, 0.10), (0.33, -0.16), (0.20, -0.42), (0.0, -0.48), (-0.20, -0.42), (-0.33, -0.16), (-0.26, 0.10), (-0.15, 0.40))
    c.polygon(q(pear), fill=tint("#2E4A2B", 0.10), color="ink", width=0.8)
    c.polygon(q(pear * 0.91), fill="#D9DE8E", color=None)
    c.polygon(q(pear * 0.76), fill="#EEEBB4", color=None)
    c.polygon(q(oval(0.0, -0.15, 0.155)), fill="#8A5A34", color="ink", width=0.7)
    for a, b in ((0.42, -0.14), (0.52, -0.32), (0.36, -0.42)):
        c.polygon(oval(x + a, y + b, 0.15), fill="#C8412F", color="ink", width=0.8)
        for m in range(3):
            t = np.radians(120 * m + 40)
            c.polygon(oval(x + a + 0.072 * np.cos(t), y + b + 0.072 * np.sin(t), 0.037, 0.037, 14), fill="#F0A48C", color=None)
    # the bars
    for x0, rows in ((0.62, LEFT), (3.40, RIGHT)):
        for i, (name, v) in enumerate(rows):
            yy = 1.50 - 0.27 * i
            say(c, x0 - 0.05, yy, name, pos="left", gap=0)
            long, total, at = 1.84, sum(v), x0
            for (_, colour), g in zip(PARTS, v):
                if g:
                    rect(c, at, yy - 0.085, at + long * g / total, yy + 0.085, colour)
                    at += long * g / total
            rect(c, x0, yy - 0.085, x0 + long, yy + 0.085, None, "ink", 0.8)
    at = 0.18
    for (name, colour), step in zip(PARTS, (0.86, 1.36, 0.80, 0.94, 0.6)):
        rect(c, at, 0.12, at + 0.15, 0.27, colour, "ink", 0.7)
        say(c, at + 0.21, 0.195, name, pos="right", gap=0)
        at += step
