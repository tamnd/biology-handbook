"""E4, Chapter 15, fig:e4-15-summary (summary.md). The whole chapter on one line of time. The curve is the smooth column of
data/E4/deep-sea-thermometer (Westerhold and others, 2020, CC BY 4.0); the drawings are our own and not to one scale."""

import numpy as np

from _e4_15 import SEA, beast, climate, foot, lead, line, mammoth, palm, say, w, whale
from bhb.figlib import figure, tint

W, H = w(1), 3.6
AXIS = 2.42


def xt(t):
    return 0.42 + (66 - t) * 0.0585


def ice(c, x, y):
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.10), (x - 0.42, y + 0.10)], fill=SEA, color=None)
    t = np.radians(np.linspace(0, 180, 30))
    c.polygon([(x + 0.34 * np.cos(a), y + 0.08 + 0.27 * np.sin(a) ** 0.7) for a in t], fill=tint("water", 0.92), color="ink", width=0.8)
    line(c, (x - 0.42, y + 0.10), (x - 0.34, y + 0.10), width=0.6)
    line(c, (x + 0.34, y + 0.10), (x + 0.42, y + 0.10), width=0.6)


def grass(c, x, y):
    rs = np.random.RandomState(4)
    for u in np.linspace(-0.27, 0.27, 19):
        high, lean = 0.26 + 0.14 * rs.rand(), 0.07 + 0.05 * rs.rand()
        c.spline([(x + u, y), (x + u + 0.2 * lean, y + 0.6 * high), (x + u + lean, y + high)], color=tint("plastid", 0.15), width=0.9)
    line(c, (x - 0.32, y), (x + 0.34, y), width=0.6)


@figure("e4-15-summary", size=(W, H), aspect="equal",
        alt="A time line from 66 million years ago to today, with a falling curve of climate above it from warm to cold. Under it stand small drawings at their times: a small mammal at 66, a palm at"
            " 53, a whale with legs at 48, a whale with a fluke at 37, ice at 34, grass at about 25, a one-toed foot at 5, and at the right end a mammoth with a dashed outline and the words"
            " people, climate, both.")
def summary(c):
    c.view(0, W, 0, H)
    pts = [(xt(r["age_ma"]), 3.42 - 0.76 * (r["d18o_smooth"] + 0.6) / 5.2) for r in climate("sixty-six-million-years") if "d18o_smooth" in r and r["age_ma"] <= 66]
    c.path(pts, color="ink", width=1.2)
    say(c, 0.02, 3.42, "warm", pos="right")
    say(c, xt(0) + 0.05, 2.68, "cold", pos="right")
    line(c, (xt(66), AXIS), (xt(0), AXIS), width=1.0)
    for t in (60, 50, 40, 30, 20, 10, 0):
        line(c, (xt(t), AXIS), (xt(t), AXIS + 0.05), width=0.7)
        if t in (60, 40, 20):
            say(c, xt(t), AXIS + 0.14, str(t))
    say(c, xt(0), AXIS + 0.14, "today")
    say(c, xt(30), AXIS + 0.14, "million years ago")
    # upper row
    lead(c, (xt(66), AXIS), (xt(66), 1.97))
    beast(c, 0.32, 1.72, 0.40, width=0.7, dash="solid")
    say(c, 0.42, 1.57, "mammals")
    lead(c, (xt(48), AXIS), (1.62, 2.10))
    whale(c, "Pakicetus", 1.20, 1.72, 0.80, width=0.4, ghost=False, fine=False)
    say(c, 1.62, 1.57, "legs")
    lead(c, (xt(25), AXIS), (2.86, 2.16))
    grass(c, 2.84, 1.72)
    say(c, 2.84, 1.57, "grass")
    lead(c, (xt(5), AXIS), (3.82, 2.23))
    foot(c, "Equus", 3.80, 1.72, 0.46, width=0.5, top=False)
    say(c, 3.80, 1.57, "one toe")
    # lower row
    lead(c, (xt(53), AXIS), (1.02, 2.0), (1.02, 1.08))
    palm(c, 0.98, 0.50, 0.56, width=0.6)
    say(c, 1.0, 0.35, "palms")
    lead(c, (xt(37), AXIS), (2.20, 0.98))
    whale(c, "Dorudon", 1.72, 0.55, 0.92, width=0.4, ghost=True, fine=False)
    say(c, 2.18, 0.35, "a fluke")
    lead(c, (xt(34), AXIS), (2.36, 1.30), (3.10, 0.96))
    ice(c, 3.20, 0.50)
    say(c, 3.20, 0.35, "ice")
    # the end
    lead(c, (xt(0), AXIS), (4.55, 1.60))
    mammoth(c, 4.10, 0.80, 0.66, fine=False, width=0.7, dash="dashed", fill=tint("membrane", 0.86), far=tint("membrane", 0.80))
    for k, one in enumerate(("people, climate,", "or both")):
        say(c, 4.62, 0.62 - 0.165 * k, one)
