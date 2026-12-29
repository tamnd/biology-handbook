"""E4, Chapter 12, fig:e4-12-sea-floor (01-the-permian-world.md). A tropical sea floor before and after the loss, one scale for
both. The kinds follow the lists of payne2012; the places, the soft parts and the colours are restored."""

import numpy as np

from _e4_12 import (SEA, bar, box, brachiopod, claraia, curve, horn_coral, lace, lead, microbe_mound, say, sea_lily, snail, sponges, trilobite,
                    w)
from bhb.figlib import figure, tint

W, H = w(1), 3.55
CM = 0.05


def floor(x, base):
    return base + 0.02 * np.sin(2.1 * x) + 0.012 * np.sin(5.3 * x + 1)


@figure("e4-12-sea-floor", size=(W, H), aspect="equal",
        alt="Two drawings of a sea floor with a scale bar of 10 centimetres. Panel a, before the loss: a mound of sponges, sea lilies, horn corals, "
            "bryozoans like lace, brachiopods, a snail and a trilobite, with burrows below. Panel b, soon after: a dark flat floor with fine "
            "layers, a low mound of microbes, many flat shells and one small snail.")
def sea_floor(c):
    c.view(0, W, 0, H)
    x = np.linspace(0, W, 80)
    # ---- (a)
    y0, y1, base = 1.83, 3.52, 2.24
    box(c, 0, y0, W, y1, SEA)
    c.polygon([(0, y0)] + [(u, floor(u, base)) for u in x] + [(W, y0)], fill=tint("membrane", 0.72), color=None, width=0)
    c.path([(u, floor(u, base)) for u in x], color="ink", width=0.8)
    for p in ([(0.55, 2.22), (0.5, 2.08), (0.62, 1.97), (0.86, 1.95)], [(1.62, 2.25), (1.66, 2.05), (1.6, 1.92)], [(2.35, 2.22), (2.33, 2.05), (2.45, 1.96), (2.6, 2.02), (2.63, 2.24)],
              [(4.62, 2.24), (4.66, 2.06), (4.82, 1.96), (5.02, 1.98)]):
        c.path(curve(p, 10), color="ink", width=3.6)
        c.path(curve(p, 10), color=tint("membrane", 0.35), width=2.6)
    sponges(c, 0.72, 2.21, 1.14)
    for u, high, s in ((2.14, 1.04, 0.05), (2.52, 0.72, -0.04), (2.86, 1.06, 0.03)):
        sea_lily(c, u, floor(u, base) - 0.01, high, sway=s)
    lace(c, 3.4, 2.2, 0.5)
    horn_coral(c, 4.1, 2.2, 0.4, flip=True)
    horn_coral(c, 4.38, 2.21, 0.33)
    for u, v, s, t in ((1.68, 2.3, 0.2, -8), (3.04, 2.2, 0.21, 10), (3.72, 2.13, 0.2, -12), (3.0, 1.99, 0.17, 170), (4.28, 2.1, 0.18, 14)):
        brachiopod(c, u, v, s, turn=t)
    snail(c, 4.85, 2.23, 0.24, flip=True)
    trilobite(c, 3.4, 2.03, 0.28, turn=8)
    say(c, 0.06, y1 - 0.12, "(a)~before the loss", pos="right")
    say(c, 0.72, 3.03, "sponges")
    say(c, 3.18, 3.36, "sea lilies", pos="right")
    say(c, 3.4, 2.84, "bryozoans")
    say(c, 4.28, 2.86, "horn corals")
    say(c, 4.9, 2.58, "snail")
    say(c, 1.2, 1.95, "burrows")
    say(c, 3.62, 1.94, "trilobite", pos="right")
    lead(c, (1.7, 2.41), (1.66, 2.66))
    say(c, 1.56, 2.76, "brachiopod")
    bar(c, 4.62, 3.33, 10 * CM, "10 cm")
    box(c, 0, y0, W, y1, None, "ink", 0.9)
    # ---- (b)
    y0, y1, base = 0.03, 1.72, 0.52
    box(c, 0, y0, W, y1, tint("water", 0.72))
    c.polygon([(0, y0)] + [(u, base + 0.3 * (floor(u, base) - base)) for u in x] + [(W, y0)], fill=tint("ink", 0.62), color=None, width=0)
    for y in np.linspace(y0, base, 11)[1:-1]:      # the lines stop beside the label
        for p, q in (((0, 1.52), (3.78, W)) if 0.04 < y < 0.32 else ((0, W),)):
            c.segment((p, y), (q, y), color=tint("ink", 0.35), width=0.5)
    c.path([(u, base + 0.3 * (floor(u, base) - base)) for u in x], color="ink", width=0.8)
    microbe_mound(c, 1.3, base - 0.01, 1.5, 0.46, layers=9)
    rs = np.random.RandomState(8)
    for k, u in enumerate((0.22, 0.42, 2.18, 2.36, 2.58, 2.78, 2.96, 3.2, 3.41, 3.6, 3.83, 4.05, 4.52, 4.72, 4.94, 5.12)):
        claraia(c, u, base + 0.02 + 0.055 * (k % 3 == 1), 0.17 + 0.03 * rs.rand(), turn=rs.uniform(-35, 35) + 180 * (k % 2), rays=0.2, width=0.6)
    snail(c, 4.3, base, 0.12, flip=True)
    say(c, 0.06, y1 - 0.12, "(b)~soon after", pos="right")
    say(c, 1.3, 1.14, "mound of microbes")
    say(c, 3.0, 0.86, r"\textit{Claraia}")
    say(c, 4.3, 0.86, "snail")
    lead(c, (4.3, 0.76), (4.3, 0.63))
    say(c, 2.65, 0.15, "fine layers, no burrows", color="white")
    bar(c, 4.62, 1.53, 10 * CM, "10 cm")
    box(c, 0, y0, W, y1, None, "ink", 0.9)
