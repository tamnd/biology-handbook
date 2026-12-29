"""B1, Chapter 11, fig:b1-11-streptomyces-strip (04-soil-and-the-smell-of-rain.md). From a spore to a chain of spores in five steps."""

import math

import numpy as np

from _b1_11 import BROWN, PALE, SOIL, number, oval, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.30
P = W / 5
G = 1.06
PANELS = 5
NAMES = ["a spore wakes", "tips grow", "enzymes cut", "into the air", "spores leave"]


def threads(seed, n, reach, x, y):
    """Branched threads that grow down and to the sides from (x, y)."""
    rs = np.random.RandomState(seed)
    out, tips = [], []
    queue = [((x, y), math.radians(-90 + d), reach) for d in ((-55, 50) if n < 3 else (-65, 0, 65))]
    while queue and len(out) < n:
        p, a, left = queue.pop(0)
        pts = [p]
        m = max(3, int(left / 0.07))
        for i in range(m):
            a += rs.uniform(-0.35, 0.35)
            q = (pts[-1][0] + 0.07 * math.cos(a), pts[-1][1] + 0.07 * math.sin(a))
            if not (x - 0.44 < q[0] < x + 0.44 and 0.36 < q[1] < G - 0.08):
                break
            pts.append(q)
            if i % 3 == 1 and left > 0.2:
                queue.append((q, a + rs.choice([-1, 1]) * rs.uniform(0.6, 1.0), left * 0.62))
        if len(pts) > 2:
            out.append(np.array(pts))
            tips.append((pts[-1], a))
    return out, tips


@figure("b1-11-streptomyces-strip", size=(W, H), aspect="equal",
        alt="A strip of five panels with a line for the surface of the soil. Panel 1: a round spore with two short threads. Panel 2: a branched network of threads in the soil with small arrows at the tips. "
            "Panel 3: a larger network between crumbs of leaf, with small dots of enzyme around the threads. Panel 4: three threads rise from the surface into the air, and the network below is partly drawn with broken lines. "
            "Panel 5: the threads in the air are chains of round spores, and some spores fly off.")
def strip(c):
    c.view(0, W, 0, H)
    for k in range(5):
        a, b = P * k + 0.03, P * (k + 1) - 0.03
        x = (a + b) / 2
        c.polygon([(a, 0.30), (b, 0.30), (b, G), (a, G)], fill=SOIL, color=None)
        c.segment((a, G), (b, G), color="ink", width=1.0)
        number(c, a + 0.13, H - 0.14, k + 1)
        say(c, x, 0.12, NAMES[k])
        y = G - 0.10
        if k == 0:
            c.spline([(x + 0.07, 0.72), (x + 0.20, 0.66), (x + 0.30, 0.55)], color="ink", width=2.4, cap="round")
            c.spline([(x - 0.07, 0.72), (x - 0.18, 0.80), (x - 0.24, 0.90)], color="ink", width=2.4, cap="round")
            c.circle((x, 0.72), 0.085, fill="white", color="ink", width=1.2)
            continue
        net, tips = threads(5, 5 if k == 1 else 9, 0.42 if k == 1 else 0.52, x, y)
        if k in (2, 3, 4):
            rs = np.random.RandomState(8)
            for dx, dy in ((-0.28, 0.72), (0.26, 0.86), (0.10, 0.46)) if k == 2 else ():
                c.polygon(sh.blob(0.10, 0.055, rough=0.12, rs=rs, n=20) + np.array([x + dx, dy]), fill=BROWN, color="ink", width=0.6)
        for i, line in enumerate(net):
            old = k >= 3 and i % 2 == 0
            c.path(line, color="ink", width=1.0 if old else 1.5, **({"dash": "dashed"} if old else {}))
        if k == 1:
            for p, a1 in tips[:4]:
                c.arrow(p, (p[0] + 0.11 * math.cos(a1), p[1] + 0.11 * math.sin(a1)), color="accent", width=1.2)
        if k == 2:
            rs = np.random.RandomState(3)
            for line in net:
                for p in line[1::2]:
                    c.circle((p[0] + rs.uniform(-0.05, 0.05), p[1] + rs.uniform(-0.05, 0.05)), 0.014, fill="accent", color=None)
        if k >= 3:
            for dx, high, lean in ((-0.22, 0.62, -0.05), (0.02, 0.80, 0.04), (0.24, 0.55, 0.08)):
                s = np.linspace(0, 1, 12)
                line = np.stack([x + dx + lean * np.sin(2.4 * s), G - 0.12 + (high + 0.12) * s], axis=1)
                if k == 3:
                    c.path(line, color="ink", width=2.2)
                else:
                    c.path(line[:4], color="ink", width=2.2)
                    for p in sh.resample(line[3:], int(high / 0.085)):
                        c.circle(tuple(p), 0.040, fill=PALE, color="ink", width=0.8)
            if k == 4:
                for dx, dy in ((-0.38, 0.88), (-0.08, 1.02), (0.36, 0.86), (0.16, 0.96)):
                    c.circle((x + dx, G + dy), 0.040, fill=PALE, color="ink", width=0.8)
