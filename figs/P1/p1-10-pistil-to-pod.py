"""P1, Chapter 10, fig:p1-10-pistil-to-pod (01-inside-one-flower.md). A bean pistil with six ovules and the pod it becomes."""

import numpy as np

from _p1_10 import CREAM, LEAF, YOUNG, curve, lead, line, loop, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.05


@figure("p1-10-pistil-to-pod", size=(W, H), aspect="equal",
        alt="Two drawings joined by an arrow. Left, a bean pistil opened from the side: a flat green ovary with six small ovules in a row on short stalks at the upper edge, a "
            "style that curls upwards, and a stigma at its end. Right, a ripe pod opened from the side with five large beans on short stalks at the upper edge and one small "
            "shrivelled one. At the tip of the pod is a dry thread, the rest of the style.")
def pistil_to_pod(c):
    c.view(0, W, 0.40, 0.40 + H)
    # the pistil
    out = [(0.08, 1.28), (0.30, 1.46), (0.90, 1.52), (1.34, 1.46), (1.56, 1.34), (1.34, 1.16), (0.86, 1.06), (0.30, 1.10)]
    line(c, (0.02, 1.28), (0.12, 1.28), color="plastid", width=4.5)
    st = curve([(1.50, 1.34), (1.86, 1.42), (1.96, 1.72), (1.76, 1.98), (1.46, 1.94), (1.42, 1.74)], 120)
    c.polygon(sh.tube(st, np.linspace(0.11, 0.05, 120)), fill=LEAF, color="ink", width=0.8)
    for k in range(78, 114, 5):
        n = sh.normals(st)[k]
        for m in (1, -1):
            c.path([st[k], st[k] + m * 0.075 * n], color="ink", width=0.5)
    c.circle(st[-1], 0.05, fill="series2", color="ink", width=0.7)
    c.polygon(loop(out), fill=LEAF, color="ink", width=1.1)
    ins = [(0.18, 1.28), (0.34, 1.40), (0.90, 1.45), (1.30, 1.40), (1.44, 1.33), (1.30, 1.23), (0.86, 1.14), (0.34, 1.17)]
    c.polygon(loop(ins), fill=tint("plastid", 0.88), color="ink", width=0.6)
    for k in range(6):
        x = 0.36 + 0.185 * k
        top = 1.415 + 0.03 * (1 - abs(k - 2.5) / 2.5)
        c.path([(x, top), (x, 1.34)], color="ink", width=1.0)
        c.polygon(oval(x + 0.005, 1.285, 0.062, 0.05), fill="white", color="ink", width=0.8)
    # the pod
    line(c, (2.62, 1.66), (2.74, 1.60), (2.88, 1.50), color="ink", width=4.4)
    line(c, (2.62, 1.66), (2.74, 1.60), (2.88, 1.50), color="plastid", width=3.0)
    pod = [(2.84, 1.50), (3.00, 1.64), (3.50, 1.66), (4.20, 1.58), (4.74, 1.44), (4.98, 1.22), (4.72, 1.06), (4.20, 1.02), (3.50, 1.06), (3.02, 1.16)]
    line(c, (4.95, 1.22), (5.06, 1.12), (5.10, 0.98), (5.20, 0.92), color="membrane", width=1.4)
    c.polygon(loop(pod), fill=tint("membrane", 0.55), color="ink", width=1.1)
    mid = np.mean(loop(pod), axis=0)
    c.polygon((loop(pod) - mid) * (0.955, 0.80) + mid, fill=CREAM, color="ink", width=0.6)
    for k, x in enumerate((3.10, 3.44, 3.78, 4.09, 4.38, 4.69)):
        top = np.interp(x, [3.0, 3.5, 4.2, 4.74], [1.585, 1.605, 1.525, 1.385])
        cy = np.interp(x, [3.0, 4.2, 4.7], [1.38, 1.29, 1.23])
        if k == 3:
            c.path([(x, top), (x, 1.41)], color="ink", width=1.0)
            c.polygon(loop([(x - 0.055, 1.385), (x, 1.415), (x + 0.05, 1.37), (x + 0.02, 1.35), (x + 0.03, 1.31), (x - 0.03, 1.32)]), fill="muted", color="ink", width=0.7)
            continue
        c.path([(x, top), (x, cy + 0.10)], color="ink", width=1.4)
        c.polygon(loop([(x - 0.145, cy + 0.02), (x - 0.09, cy + 0.12), (x + 0.07, cy + 0.12), (x + 0.145, cy + 0.01), (x + 0.08, cy - 0.12), (x - 0.08, cy - 0.12)]) if k < 5
                  else oval(x - 0.01, cy, 0.11, 0.10), fill=tint("series2", 0.35), color="ink", width=0.9)
    c.arrow((2.12, 1.28), (2.56, 1.28), color="ink", width=1.8)
    # words
    say(c, 0.42, 0.66, "ovule")
    lead(c, (0.44, 0.78), (0.54, 1.23))
    say(c, 1.10, 0.66, "ovary")
    lead(c, (1.12, 0.78), (1.20, 1.10))
    say(c, 1.14, 2.32, "stigma", pos="left")
    lead(c, (1.16, 2.28), (1.39, 1.80))
    say(c, 1.96, 2.20, "style", pos="right")
    lead(c, (1.98, 2.10), (1.93, 1.86))
    say(c, 3.30, 2.12, "bean")
    lead(c, (3.30, 2.00), (3.47, 1.38))
    say(c, 4.36, 2.12, "stayed small")
    lead(c, (4.30, 2.00), (4.10, 1.42))
    say(c, 5.26, 0.52, "rest of the style", pos="left")
    lead(c, (5.02, 0.64), (5.08, 0.96))
