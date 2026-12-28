"""L5, Chapter 8, fig:l5-08-summary (summary.md). Four ways to look, and who each of them shows."""

import numpy as np

from _l5_08 import CLAY, CODE, DARK, GREY, LIGHT, PALE, bark, grass, head, lamp, moth, oval, put, rect, ring_path, say, side_beetle, stone, walls, w, woodlouse  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.55
G = 1.12
XS = [0.68, 1.99, 3.30, 4.61]


@figure("l5-08-summary", size=(W, H), aspect="equal",
        alt="A garden in section. Sheet, with a moth in rings round a lamp: who flies at night. Net, above tall grass: who sits on plants. Pot, tilted, with a woodlouse: who hides by "
            "day. Cup, in the soil, with a beetle: who walks at night. Below: name, rank, how sure, and the way you looked.")
def summary(c):
    c.view(0, W, 0, H)
    a, b, p, u = XS
    cup = walls(u, G, 0.23, 0.17, 0.40)
    c.polygon([(0, G), *cup, (W, G), (W, 0.36), (0, 0.36)], fill=LIGHT, color=None)
    c.path([(0, G), cup[0]], color="ink", width=1.1)
    c.path([cup[-1], (W, G)], color="ink", width=1.1)
    c.polygon(cup, fill="white", color=None)
    c.path(cup, color="ink", width=1.5)
    # the sheet
    rect(c, a - 0.50, G - 0.02, a + 0.50, G + 0.98, fill="white", color="ink", width=1.0)
    path = ring_path((a - 0.36, G + 0.88), (a, G + 0.42), 0.32, 0.22, (a + 0.22, G + 0.70))
    c.path(path, color="accent", width=1.2)
    moth(c, put(a + 0.28, G + 0.78, 0.22, -30), 0.5, fill=GREY, spots=False)
    lamp(c, a, G - 0.02, 0.95, 0.8)
    # the net
    grass(c, b - 0.55, b + 0.55, G, 0.52, n=26, k=0.9)
    c.segment((b + 0.60, G + 0.90), (b + 0.10, G + 0.62), color="ink", width=2.0)
    c.polygon([(b + 0.06, G + 0.80), (b - 0.36, G + 0.60), (b - 0.46, G + 0.46), (b - 0.30, G + 0.42), (b + 0.10, G + 0.44)], fill="white", color="ink", width=1.0)
    c.polygon(oval(b + 0.08, G + 0.62, 0.05, 0.185), fill=PALE, color="ink", width=1.2)
    # the pot
    q = put(p + 0.22, G + 0.01, 0.72, -30)
    c.polygon(q([(-0.62, 0), (-0.80, 0.80), (0.18, 0.80), (0, 0)]), fill=CLAY, color="ink", width=1.0)
    c.polygon(q([(-0.86, 0.78), (-0.88, 0.98), (0.26, 0.98), (0.24, 0.78)]), fill=CLAY, color="ink", width=1.0)
    woodlouse(c, p - 0.33, G + 0.075, 0.34, front=DARK, back=DARK, width=0.3)
    # the cup
    for m in (-1, 1):
        stone(c, u + 0.38 * m, G, 0.06, 0.08)
    rect(c, u - 0.50, G + 0.16, u + 0.50, G + 0.22, fill=CLAY, color="ink", width=0.9)
    bark(c, u, G - 0.385, 0.26, 0, 0.7)
    side_beetle(c, put(u - 0.01, G - 0.33, 0.25), 0.7)
    for x, name, words in zip(XS, ("Sheet", "Net", "Pot", "Cup"), ("who flies at night", "who sits on plants", "who hides by day", "who walks at night"), strict=True):
        head(c, x, H - 0.13, name)
        say(c, x, 0.53, words, size="footnotesize")
    say(c, W / 2, 0.15, "name, rank, how sure, and the way you looked")
