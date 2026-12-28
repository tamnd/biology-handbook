"""E1, Chapter 2, fig:e1-02-selection-strip. One round of natural selection on a plot of seedlings. Twelve hairy and
twelve smooth seedlings; four and two live; each leaves four young."""

import random

from _e1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4
RED, WHITE = 12, 12
LIVE_RED, LIVE_WHITE, YOUNG = 4, 2, 4
assert (LIVE_RED * YOUNG, LIVE_WHITE * YOUNG) == (16, 8)

SPOTS = [(0.7 + 1.15 * i, 0.7 + 0.95 * j) for j in range(6) for i in range(4)]
R = 0.27


def plot(c):
    c.polygon([(0, 0), (4.85, 0), (4.85, 6.15), (0, 6.15)], color="muted", width=1.0, fill="white")


def dot(c, p, red):
    c.circle(p, R, color="ink", width=0.9, fill="accent" if red else "white")


@figure("e1-02-selection-strip", size=(w(1), 2.35), panels=4, cols=4, aspect="equal",
        alt="Four panels in a row, each a plot with seedlings as dots. Red dots are hairy seedlings and white dots are"
            " smooth ones. Panel 1, they differ: twelve red and twelve white. Panel 2, most are lost: small grey crosses"
            " stand in the place of eighteen, and four red and two white dots are left. Panel 3, the rest leave young:"
            " each of the six plants has arrows to four small seeds of its own colour. Panel 4, the shares have moved: the"
            " plot is full again, with sixteen red and eight white dots.")
def strip(p1, p2, p3, p4):
    r = random.Random(11)
    kinds = [True] * RED + [False] * WHITE
    r.shuffle(kinds)
    reds = [k for k in range(24) if kinds[k]]
    whites = [k for k in range(24) if not kinds[k]]
    live = set(r.sample(reds, LIVE_RED) + r.sample(whites, LIVE_WHITE))
    for c in (p1, p2, p3, p4):
        c.view(-0.1, 4.95, -0.1, 6.25)
        plot(c)
    for k, p in enumerate(SPOTS):
        dot(p1, p, kinds[k])
        if k in live:
            dot(p2, p, kinds[k])
        else:
            for sg in (-1, 1):
                p2.segment((p[0] - 0.13, p[1] - 0.13 * sg), (p[0] + 0.13, p[1] + 0.13 * sg), color="muted", width=1.0)
    for k, red in enumerate((True, True, False, True, True, False)):
        x, y = 1.25 + 2.35 * (k % 2), 5.25 - 1.95 * (k // 2)
        for dx in (-0.78, -0.26, 0.26, 0.78):
            p3.arrow((x + 0.3 * dx, y - 0.3), (x + dx, y - 0.88), color="muted", width=0.8)
            p3.circle((x + dx, y - 1.06), 0.13, color="ink", width=0.8, fill="accent" if red else "white")
        dot(p3, (x, y), red)
    new = [True] * 16 + [False] * 8
    r.shuffle(new)
    for p, red in zip(SPOTS, new):
        dot(p4, p, red)
    for c, t in zip((p1, p2, p3, p4), ("they differ", "most are lost", "the rest leave young", "the shares moved")):
        c.caption = t
