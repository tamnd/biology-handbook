"""A1, Chapter 6, fig:a1-06-summary (summary.md). Thin, whole again, others."""

from _a1_06 import PALE, WATER, flatworm, fluke, head, put, ribbonworm, rotifer, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.25
EDGES = [(0.02, 1.72), (1.82, 3.52), (3.62, W - 0.02)]


@figure("a1-06-summary", size=(W, H), aspect="equal",
        alt="Three panels. Thin: a sheet of tissue between water above and below, with arrows of oxygen from both faces to the middle, and the words at most 0.86 millimetres. "
            "Whole again: a pale worm with one coloured dot in its tail, an arrow, and a coloured worm. Others: small pictures of a fluke, a ribbon worm with its proboscis "
            "out, a rotifer, and a fork of two lines with a question mark.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name in zip(EDGES, ("Thin", "Whole again", "Others"), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.17, name)
    # thin
    a, b = EDGES[0][0] + 0.12, EDGES[0][1] - 0.12
    x, y = (a + b) / 2, 1.18
    c.polygon([(a, y - 0.62), (b, y - 0.62), (b, y + 0.62), (a, y + 0.62)], fill=WATER, color=None)
    c.polygon([(a, y - 0.19), (b, y - 0.19), (b, y + 0.19), (a, y + 0.19)], fill=PALE, color="ink", width=0.9)
    for u in (0.13, 0.50, 0.87):
        for m in (1, -1):
            xx = a + (b - a) * u
            c.arrow((xx, y + m * 0.34), (xx, y + m * 0.04), color="accent", width=1.3)
    say(c, x, y + 0.49, "oxygen")
    say(c, x, y - 0.49, "oxygen")
    say(c, x, 0.32, "at most 0.86 mm")
    # whole again
    x = sum(EDGES[1]) / 2
    flatworm(c, x, 1.60, 1.25, color=PALE, edge="ink", width=0.8, eyes=False)
    c.circle(put(x, 1.60, 1.25)([(-0.33, 0)])[0], 0.045, fill="accent", color=None, n=30)
    c.arrow((x, 1.36), (x, 1.12), width=1.4)
    flatworm(c, x, 0.88, 1.25, color=tint("accent", 0.25), edge="ink", width=0.8)
    say(c, x, 0.42, "a body")
    say(c, x, 0.24, "from one cell")
    # others
    x = sum(EDGES[2]) / 2
    fluke(c, x - 0.40, 1.58, 0.62, angle=90)
    rotifer(c, x + 0.42, 1.60, 0.62)
    ribbonworm(c, x + 0.02, 1.02, 1.32, tube="accent")
    c.path([(x - 0.42, 0.58), (x - 0.08, 0.74), (x + 0.42, 0.74)], width=1.1)
    c.path([(x - 0.42, 0.58), (x - 0.08, 0.42), (x + 0.42, 0.42)], width=1.1, dash="dashed")
    c.circle((x - 0.44, 0.58), 0.115, fill="white", color="accent", width=1.2, n=40)
    c.text((x - 0.44, 0.58), "?", color="accent")
    say(c, x, 0.20, "two addresses")
