"""A1, Chapter 9, fig:a1-09-summary (summary.md). Skin, worm, bear."""

from _a1_09 import SHADE, bear, head, s_worm, say, tun, w
from bhb.figlib import figure

W, H = w(1), 2.35
EDGES = [(0.02, 1.72), (1.82, 3.52), (3.62, W - 0.02)]


@figure("a1-09-summary", size=(W, H), aspect="equal",
        alt="Three panels. Skin: a worm crawls out of an empty tube, with the words: shed, and one branch. Worm: a worm bent like the letter S, with the words: long muscles, "
            "pressure, a firm coat. Bear: a walking water bear and a small barrel with arrows from one to the other and back, with the words: wet is tender, dry is tough.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name in zip(EDGES, ("Skin", "Worm", "Bear"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.17, name)
    x = sum(EDGES[0]) / 2
    s_worm(c, x + 0.24, 1.40, 1.0, wide=0.15, fill=SHADE, edge="accent", width=0.9, tall=0.05)
    for m in (1, -1):
        c.spline([(x - 0.74, 1.40 + m * 0.015), (x - 0.62, 1.40 + m * 0.085), (x - 0.30, 1.40 + m * 0.125), (x + 0.12, 1.42 + m * 0.125)], color="ink", width=1.6)
    for k, words in enumerate(("shed,", "and one branch")):
        say(c, x, 0.54 - 0.19 * k, words)
    x = sum(EDGES[1]) / 2
    s_worm(c, x, 1.42, 1.38, wide=0.12, fill=SHADE, edge="accent", width=1.3, tall=0.22)
    for k, words in enumerate(("long muscles,", "pressure,", "a firm coat")):
        say(c, x, 0.73 - 0.19 * k, words)
    x = sum(EDGES[2]) / 2
    bear(c, x - 0.02, 1.68, 0.92, edge="accent", width=1.0)
    tun(c, x, 0.88, 0.50, edge="accent", width=0.9)
    c.arrow((x - 0.14, 1.30), (x - 0.14, 1.08), color="ink", width=1.2)
    c.arrow((x + 0.14, 1.08), (x + 0.14, 1.30), color="ink", width=1.2)
    for k, words in enumerate(("wet is tender,", "dry is tough")):
        say(c, x, 0.45 - 0.19 * k, words)
