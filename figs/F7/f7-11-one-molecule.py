"""F7, Chapter 11, fig:f7-11-one-molecule. (a) A thread in a hole and its current. (b) A circle that is read many times.

(a) Rule: five letters sit in the narrow place, each of the 4^5 = 1,024 windows of five letters has its own current, drawn by lot, and
noise is added. (b) Five passes of a stretch of ten letters; each pass has faults put in by lot, and the vote is taken in each column."""

import math
from collections import Counter

import numpy as np
from _f7_11 import CODE, current, head, inch, letter, lines, pore, say, tint  # noqa: F401
from bhb.figlib import figure

SEQ = "GATCAGTTTTTTTTCAGCAT"


@figure(
    "f7-11-one-molecule",
    size=(5.29, 3.6),
    alt=(
        "(a) A blue thread runs down through a hole in a membrane. Beside it the current against time goes up and down in "
        "steps. In the middle, while eight T pass, it stays flat for a long time. (b) A circle of two strands with a loop at each end. "
        "Beside it five passes of ten letters lie under each other, with a wrong or missing letter here and there in a frame. The vote below them gives "
        "G A T T C A G A C T, with no fault."
    ))
def one_molecule(c):
    inch(c)
    head(c, 0, 3.45, "(a)~A thread in a hole", pos="right", gap=0)
    x, y = 0.62, 2.55
    for side in (-1, 1):
        c.rounded_rect(x + side * 0.42 if side > 0 else 0.02, y - 0.02, x + 0.62 if side > 0 else x - 0.42, y + 0.12, 0.01, fill="#EAD9B0", color="muted", width=0.7)
    pore(c, x, y)
    t = np.linspace(0, 1, 40)
    c.spline(np.stack([x + 0.16 * np.sin(9 * t) * (np.abs(t - 0.45) > 0.17) * (t - 0.45) ** 2 * 4, y + 0.62 - 1.2 * t], axis=1), color="series1", width=2.6)
    x0, y0, wide, high = 1.75, 1.98, 3.4, 1.16
    c.arrow((x0, y0), (x0 + wide + 0.08, y0), color="ink", width=0.9)
    c.arrow((x0, y0), (x0, y0 + high + 0.12), color="ink", width=0.9)
    c.text((x0 - 0.13, y0 + high / 2), r"\rotatebox{90}{current}")
    rng = np.random.default_rng(8)
    lev = current(SEQ)
    pts, u = [], 0.0
    long = rng.uniform(0.6, 1.4, len(lev))
    total = long.sum()
    edges = []
    for v, d in zip(lev, long):
        m = max(4, int(9 * d))
        for q in range(m):
            pts.append((x0 + 0.04 + (wide - 0.1) * (u + d * q / m) / total, y0 + high * v + rng.normal(0, 0.022)))
        edges.append((u / total, (u + d) / total))
        u += d
    c.polyline(pts, color="ink", width=1.0)
    run = [k for k in range(len(lev)) if SEQ[k:k + 5] == "TTTTT"]
    a, b = edges[run[0]][0], edges[run[-1]][1]
    ax, bx = x0 + 0.04 + (wide - 0.1) * a, x0 + 0.04 + (wide - 0.1) * b
    c.segment((ax, y0 - 0.07), (bx, y0 - 0.07), color="series2", width=2.4)
    say(c, (ax + bx) / 2, y0 - 0.22, "8 letters T", color="series2")
    say(c, x0 + wide, y0 - 0.2, "time", pos="left", gap=0)
    # the circle
    head(c, 0, 1.42, "(b)~A circle, read again and again", pos="right", gap=0)
    for r, color in ((0.0, "series1"), (0.13, "series2")):
        th = np.linspace(-math.pi / 2, math.pi / 2, 20)
        p = [(1.05 + (0.34 - r) * math.cos(q), 0.62 + (0.34 - r) * math.sin(q)) for q in th] + [(0.45 + (0.34 - r) * math.cos(q), 0.62 + (0.34 - r) * math.sin(q)) for q in th + math.pi]
        c.polyline(p + [p[0]], color=color, width=2.4)
    c.circle((0.95, 0.96), 0.1, fill="#CFC6B4", color="ink", width=0.8)
    truth = "GATTCAGACT"
    passes = ["GATTCAGACT", "GAT-CAGACT", "GATTCAGACT", "GCTTCAGA-T", "GATTCAGTCT"]
    step, x1 = 0.2, 2.62
    for k, row in enumerate(passes):
        v = 1.14 - 0.19 * k
        for i, q in enumerate(row):
            px = x1 + step * i
            if q != truth[i]:
                c.rounded_rect(px - 0.075, v - 0.085, px + 0.075, v + 0.085, 0.015, fill=tint("series2", 0.72), color="series2", width=0.8)
            if q != "-":
                letter(c, px, v, q)
    vote = "".join(Counter(r[i] for r in passes).most_common(1)[0][0] for i in range(10))
    assert vote == truth
    c.segment((x1 - 0.1, 0.25), (x1 + 9.5 * step, 0.25), color="ink", width=0.9)
    for i, q in enumerate(vote):
        c.text((x1 + step * i, 0.1), r"\texttt{\textbf{" + q + "}}")
    say(c, x1 - 0.16, 0.76, "passes", pos="left", gap=0)
    say(c, x1 - 0.16, 0.1, "vote", pos="left", gap=0)
