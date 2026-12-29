"""E4, Chapter 6, fig:e4-06-opening-plate (index.md). A walk up through the tilted layers of the Flinders Ranges, a sketch.

The order of the layers (Elatina Formation with ice-laid rock, pale Nuccaleena dolostone, then a thick pile of younger rock with
the Ediacara Member near its top) follows Knoll and co-workers (2006) and Rose and co-workers (2013). Not to scale."""

import numpy as np

from _e4_06 import CODE, SAND, curve, dickinsonia, lead, person, say, stones, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
FLOOR = 0.78
LEAN = 0.62                     # how far a layer leans to the left for one inch of height
SKY = curve([(0.05, 2.32), (0.7, 2.5), (1.35, 2.38), (1.75, 2.62), (2.2, 2.3), (2.9, 2.02), (3.5, 2.12), (4.1, 2.52), (4.7, 2.66), (W - 0.05, 2.5)], n=14)


def top(x):
    return np.interp(x, SKY[:, 0], SKY[:, 1])


def crossing(foot):
    y = np.linspace(FLOOR, 3.0, 400)
    x = foot - LEAN * (y - FLOOR)
    k = int(np.argmax(y > top(x)))
    return x[k], y[k]


def band(a, b):
    p = [(max(a, 0.05), FLOOR), (min(b, W - 0.05), FLOOR)]
    xb, yb = crossing(b) if b < W + 1.0 else (W - 0.05, top(W - 0.05))
    xa, ya = crossing(a) if a > 0.3 else (0.05, top(0.05))
    if xb > W - 0.05:
        p.append((W - 0.05, FLOOR + (b - W + 0.05) / LEAN))
        if b < W + 1.0:
            p.append((xb, yb)) if xb < W - 0.05 else None
        xb, yb = W - 0.05, top(W - 0.05)
    p.append((xb, yb))
    p += [tuple(q) for q in SKY[::-1] if xa < q[0] < xb]
    p.append((xa, ya))
    return p


@figure("e4-06-opening-plate", size=(W, H), aspect="equal",
        alt="A wall of rock in a dry valley, with layers that lean to the left. At the left a dark rock full of angular stones of all sizes, then a thin pale layer, then grey layers with"
            " a gap that stands for rock left out, and at the right brown layers of sandstone. A walker with a stick goes along the foot of the wall to the right. A round window at the"
            " upper right shows a flat oval print with narrow units.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon(band(-2, 1.95), fill=tint("series2", 0.72), color=None)
    c.polygon(band(1.95, 2.3), fill="white", color=None)
    c.polygon(band(2.3, 3.75), fill=tint("muted", 0.72), color=None)
    c.polygon(band(3.75, 9.0), fill=tint("series2", 0.84), color=None)
    # stones without order in the oldest rock, below the line of the pale layer
    stones(c, (0.1, FLOOR + 0.05, 1.72, 2.3), [0.17, 0.14, 0.13, 0.11, 0.1, 0.09, 0.08, 0.075, 0.07, 0.06, 0.055, 0.05, 0.05, 0.045, 0.04, 0.04, 0.035, 0.03, 0.03, 0.03, 0.025, 0.025, 0.12, 0.09, 0.08, 0.07, 0.06, 0.06, 0.05, 0.05, 0.04, 0.04, 0.04, 0.035, 0.03, 0.03, 0.03, 0.025, 0.025, 0.025], "e4-06-plate",
           fill=tint("muted", 0.4), top=lambda x: min(top(x) - 0.05, FLOOR + (1.93 - x) / LEAN - 0.06))
    for a, wide in ((1.95, 1.0), (2.3, 1.0), (3.75, 1.0)):
        c.segment((a, FLOOR), crossing(a), color="ink", width=wide)
    for a in (2.42, 2.55, 2.68, 3.3, 3.42, 3.55, 3.65):
        c.segment((a, FLOOR), crossing(a), color="muted", width=0.5)
    for a in (3.98, 4.25, 4.45, 4.75, 4.95):
        c.segment((a, FLOOR), crossing(a), color="ink", width=0.5)
    c.segment((W - 0.05, FLOOR + 0.12), crossing(W + 0.02), color="ink", width=0.5)
    c.segment((W - 0.05, FLOOR + 0.55), crossing(W + 0.28), color="ink", width=0.5)
    # rock left out
    a, b = crossing(2.86), crossing(3.12)
    c.polygon([(2.86, FLOOR), (3.12, FLOOR), (b[0], b[1] + 0.02), (a[0], a[1] + 0.02)], fill="white", color=None)
    for f, p in ((2.86, a), (3.12, b)):
        c.path([(f, FLOOR), p], color="ink", width=0.8, dash="dashed")
    c.path(SKY, color="ink", width=1.0)
    c.path([(0.05, FLOOR), (W - 0.05, FLOOR)], color="ink", width=1.4)
    person(c, 2.12, FLOOR + 0.01, 0.42)
    # the window
    x, y, r = 4.62, 2.78, 0.62
    c.circle((x, y), r, fill=SAND, color="ink", width=1.2, n=80)
    dickinsonia(c, x, y, 0.92, turn=-24, n=26, width=0.8, fine=0.35)
    lead(c, (x - 0.12, y - r), (x - 0.22, 1.85))
    say(c, 0.8, 0.56, ["rock that ice", "left behind"])
    say(c, 2.12, 0.56, ["pale carbonate", "rock"])
    say(c, 3.1, 0.56, "left out")
    say(c, 4.42, 0.56, ["sandstone with", "large bodies"])
    c.arrow((0.75, 0.14), (4.55, 0.14), color="muted", width=1.2)
    say(c, 0.68, 0.14, "older", pos="left")
    say(c, 4.62, 0.14, "younger", pos="right")
