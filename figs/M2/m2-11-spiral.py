"""M2, Chapter 11, fig:m2-11-spiral. Seven rounds for palmitate, and which carbons leave in which round."""

import numpy as np
from _m2_11 import carbon, inch, lines
from bhb.figlib import figure

R0, D = 1.52, 0.187  # outer radius, and how much a round takes


@figure(
    "m2-11-spiral",
    size=(5.28, 3.45),
    alt=(
        "Left: a spiral that runs clockwise and inwards in seven rounds. Where it passes the top it has the numbers 16, 14, 12, 10, 8, 6, 4 and"
        " 2, the carbon atoms that are left in the chain. At the lower left each round gives off a small coloured pair of discs. Right: a"
        " chain of 16 numbered carbon atoms folded into eight rows of two. Dashed lines between the rows are the cuts 1 to 7. The first"
        " pair is carbons 1 and 2, the last pair 15 and 16, and each pair is one acetyl-CoA."
    ))
def spiral(c):
    inch(c)
    t = np.linspace(0, 7, 900)
    r = R0 - D * t
    a = np.pi / 2 - 2 * np.pi * t
    pts = np.stack([r * np.cos(a), r * np.sin(a)], axis=1)
    c.path(pts[:-14], width=1.5, layer=2)
    for k in range(8):
        y = R0 - D * k
        c.circle((0, y), 0.088, n=32, fill="white", color="white", width=0.3, layer=3)
        c.label((0, y), str(16 - 2 * k), pos="center")
    for k in range(7):  # arrow heads on the right side, pairs on the lower left
        i = int((k + 0.22) / 7 * 899)
        c.path(pts[i : i + 5], arrow="->", width=1.5, layer=3)
        j = int((k + 0.62) / 7 * 899)
        p = pts[j]
        u = p / np.hypot(*p)
        v = np.array([-u[1], u[0]])
        for s in (-0.036, 0.036):
            c.circle(tuple(p + s * v), 0.036, n=20, fill="accent", color="accent", width=0.4, layer=5)
    lines(c, (0, -1.72), "seven rounds")
    x, y, s = 2.24, 1.42, 0.375
    prev = None
    for k in range(8):
        yk = y - k * s
        order = (0, 1) if k % 2 == 0 else (1, 0)
        two = [(x + 0.36 * o, yk) for o in order]
        if prev:
            c.segment(prev, two[0], width=1.1, layer=1)
        c.segment(two[0], two[1], width=1.1, layer=1)
        prev = two[1]
        for i, p in enumerate(two):
            carbon(c, p, 2 * k + 1 + i, k == 0, r=0.105)
        if k < 7:
            m = yk - s / 2
            c.segment((x - 0.2, m), (x + 0.58, m), color="accent", width=1.1, dash="densely dashed", layer=4)
            c.text((x + 0.66, m), f"cut {k + 1}", pos="right")
    c.text((x + 0.18, -1.72), "16 carbon atoms")
    lines(c, (x + 1.33, 0.1), "7 cuts|make|8 pairs")
