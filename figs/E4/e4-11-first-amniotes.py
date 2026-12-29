"""E4, Chapter 11, fig:e4-11-first-amniotes (04-an-egg-for-dry-land.md). A clawed print and the dates of the first amniotes.

Dates of the tracks: Long and co-workers (2025). Hylonomus from Joggins, about 318 million years. Mean 319 of thirty studies of genes with
the range 334.7 to 308.5 as given by Long and co-workers. Melanedaphodon, 307 million years: Mann and co-workers (2023). The print on the
left is a sketch after the words of the description and no copy of a print;
the text of the description gives no length of a print, so the sketch has no scale."""

import numpy as np

from _e4_11 import CODE, LINE, SAND, footprint, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
X0, X1, A, B = 1.98, 5.1, 370.0, 300.0


@figure("e4-11-first-amniotes", size=(W, H), aspect="equal",
        alt="Left: a sketch of one footprint with five toes and claw marks, among small rain pits. Right: a chart with time from 370 million years ago on the left"
            " to 300 on the right. Four rows: tracks from Barjarg, a hollow bar from 358.9 to 354; Hylonomus from Joggins, a hollow dot at 318; genes, 30 studies, a bar from 308.5 to 334.7"
            " with a mark at 319; the oldest accepted bones, Melanedaphodon, a full dot at 307. The border between the Devonian and the Carboniferous is marked at 358.9.")
def first(c):
    c.view(0, W, 0, H)
    r = sh.rng("rain")
    # the slab
    slab = sh.blob(0.82, 1.2, rough=0.05, rs=r, n=60)
    c.polygon(put_slab(slab, 0.88, 1.75), fill=SAND, color="ink", width=0.9)
    pits = []
    while len(pits) < 40:
        a, v = r.uniform(0, 2 * np.pi), np.sqrt(r.uniform(0, 1))
        p = np.array([0.88 + 0.68 * v * np.cos(a), 1.75 + 1.05 * v * np.sin(a)])
        if (abs(p[0] - 0.88) < 0.7 and 1.2 < p[1] < 2.5) or any(np.hypot(*(p - o)) < 0.11 for o in pits):
            continue
        pits.append(p)
    for p in pits:
        c.circle(p, r.uniform(0.018, 0.035), fill=tint("wall", 0.45), color="ink", width=0.4, n=16)
    footprint(c, 0.9, 1.38, 1.1, turn=6)
    say(c, 0.88, 0.3, "a clawed print")
    # the chart
    X = lambda t: X0 + (A - t) / (A - B) * (X1 - X0)  # noqa: E731
    c.polygon([(X(370), 0.62), (X(358.9), 0.62), (X(358.9), 2.95), (X(370), 2.95)], fill=tint("membrane", 0.72), color=None)
    c.polygon([(X(358.9), 0.62), (X(300), 0.62), (X(300), 2.95), (X(358.9), 2.95)], fill=tint("membrane", 0.9), color=None)
    c.segment((X(358.9), 0.62), (X(358.9), 2.95), color="ink", width=0.7, dash="dashed")
    c.segment((X(370), 0.62), (X(300), 0.62), color="ink", width=0.9)
    for t in range(370, 299, -10):
        c.segment((X(t), 0.62), (X(t), 0.57), color="ink", width=0.7)
    for t in (360, 340, 320, 300):
        say(c, X(t), 0.45, str(t))
    say(c, (X0 + X1) / 2, 0.2, "million years ago")
    say(c, X(358.9), 3.08, "358.9")
    rows = (2.65, 2.08, 1.51, 0.94)
    y = rows[0]
    c.polygon([(X(358.9), y - 0.07), (X(354), y - 0.07), (X(354), y + 0.07), (X(358.9), y + 0.07)], fill="white", color="ink", width=1.2)
    say(c, X(354) + 0.12, y, "tracks, Barjarg", pos="right")
    y = rows[1]
    c.circle((X(318), y), 0.06, fill="white", color="ink", width=1.2)
    say(c, X(318) - 0.14, y, "bones, Joggins", pos="left")
    y = rows[2]
    c.polygon([(X(334.7), y - 0.05), (X(308.5), y - 0.05), (X(308.5), y + 0.05), (X(334.7), y + 0.05)], fill=tint("rna", 0.45), color="ink", width=0.8)
    c.segment((X(319), y - 0.1), (X(319), y + 0.1), color="ink", width=1.6)
    say(c, X(334.7) - 0.1, y, "genes", pos="left")
    y = rows[3]
    c.circle((X(307), y), 0.06, fill="ink", color="ink", width=1.2)
    say(c, X(307) - 0.14, y, "oldest accepted bones", pos="left")


def put_slab(pts, x, y):
    return np.asarray(pts) + np.array([x, y])
