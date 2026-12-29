"""A2, Chapter 11, fig:a2-11-node-section (Section 5). A lymph node cut open. 5 millimetres are 1.05 inch."""

import numpy as np

from _a2_11 import BLOOD, CELL, LYMPH, WALL, GLAND, closed, lead, line, say, small, vessel, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
CX = 2.62
BEAN = [(0.0, 0.62), (0.50, 0.52), (1.05, 0.56), (1.46, 0.92), (1.44, 1.42), (1.02, 1.82), (0.36, 2.00), (-0.36, 2.00), (-1.02, 1.82), (-1.44, 1.42), (-1.46, 0.92), (-1.05, 0.56), (-0.50, 0.52)]


@figure("a2-11-node-section", size=(W, H), aspect="equal",
        alt="A cut through a bean-shaped lymph node. Three vessels with valves enter on the round side. Lymph runs in a gap under the capsule, then through a mesh in the middle, and leaves by one vessel at the "
            "notch. Round clusters of cells lie under the round side. An artery and a vein also use the notch. A bar of 5 millimetres stands below.")
def node(c):
    c.view(0, W, 0, H)
    bean = sh.resample(closed(np.asarray(BEAN) * [1, 1] + [CX, 0.22]), 160, closed=True)
    # the vessels in
    for x, y, u, v in ((CX - 1.62, 3.14, CX - 0.92, 2.00), (CX, 3.36, CX, 2.20), (CX + 1.62, 3.14, CX + 0.92, 2.00)):
        vessel(c, [(x, y), ((x + u) / 2 + 0.05 * np.sign(x - u), (y + v) / 2 + 0.04), (u, v)], 0.24, valves=(0.30,))
        d = np.array([u - x, v - y]) / np.hypot(u - x, v - y)
        c.arrow(np.array([u, v]) - 0.50 * d, np.array([u, v]) - 0.24 * d, color="ink", width=1.6)
    # the vessels at the notch
    c.spline([(CX - 0.42, 0.10), (CX - 0.30, 0.50), (CX - 0.14, 0.86), (CX - 0.34, 1.20)], color="energy", width=4.6, cap="round")
    c.spline([(CX + 0.42, 0.10), (CX + 0.30, 0.50), (CX + 0.14, 0.86), (CX + 0.34, 1.20)], color="dna", width=5.4, cap="round")
    inner = sh.offset(bean, -0.115)
    c.polygon(bean, fill=LYMPH, color="ink", width=2.0)
    for x, u in ((CX - 0.92, 1), (CX, 0), (CX + 0.92, -1)):
        y = 1.99 if u else 2.215
        c.polygon(sh.place([(-0.10, -0.05), (0.10, -0.05), (0.10, 0.06), (-0.10, 0.06)], (x, y), 32 * u), fill=LYMPH, color=None)
    c.polygon(inner, fill=GLAND, color="ink", width=0.8)
    # the mesh in the middle: ways for the lymph
    ways = [[(-1.02, 0.78), (-0.60, 0.92), (-0.20, 0.86), (0.0, 0.70)], [(1.02, 0.78), (0.60, 0.92), (0.20, 0.86), (0.0, 0.70)], [(-0.86, 1.18), (-0.46, 1.12), (-0.14, 0.98), (0.0, 0.76)],
            [(0.86, 1.18), (0.46, 1.12), (0.14, 0.98), (0.0, 0.76)], [(-0.30, 1.34), (-0.08, 1.14), (0.0, 0.84)], [(0.30, 1.34), (0.08, 1.14), (0.0, 0.84)], [(-0.60, 0.92), (-0.46, 1.12), (-0.30, 1.34)],
            [(0.60, 0.92), (0.46, 1.12), (0.30, 1.34)], [(-0.20, 0.86), (-0.14, 0.98), (-0.08, 1.14), (0.08, 1.14), (0.14, 0.98), (0.20, 0.86)]]
    for v, col in ((6.4, "wall"), (5.0, LYMPH)):
        for q in ways:
            line(c, *[(CX + x, 0.22 + y) for x, y in q], color=col, width=v)
    # clusters under the round side
    rs = sh.rng("clusters")
    for u, v in ((-1.10, 1.24), (-0.70, 1.58), (-0.24, 1.70), (0.24, 1.70), (0.70, 1.58), (1.10, 1.24)):
        x, y = CX + u, 0.16 + v
        c.circle((x, y), 0.185, fill=tint("dna", 0.62), color="dna", width=0.8)
        c.circle((x, y), 0.095, fill=tint("dna", 0.86), color=None)
        for k in range(12):
            g = 2 * np.pi * k / 12
            c.circle((x + 0.140 * np.cos(g), y + 0.140 * np.sin(g)), 0.020, fill="dna", color=None, n=10)
    # out at the notch
    vessel(c, [(CX, 0.98), (CX, 0.60), (CX, 0.02)], 0.25, valves=(0.60,))
    c.polygon([(CX - 0.115, 0.92), (CX + 0.115, 0.92), (CX + 0.115, 1.02), (CX - 0.115, 1.02)], fill=LYMPH, color=None)
    c.arrow((CX, 0.92), (CX, 0.62), color="ink", width=1.6)
    say(c, 0.02, 3.20, "lymph in", pos="right")
    lead(c, (0.46, 3.09), (1.10, 2.93))
    say(c, W - 0.02, 2.34, "gap under the capsule", pos="left")
    lead(c, (4.55, 2.22), (3.95, 1.56))
    say(c, 0.02, 2.36, "cluster", pos="right")
    lead(c, (0.58, 2.30), (1.42, 1.48))
    say(c, W - 0.02, 0.62, "mesh", pos="left")
    lead(c, (4.60, 0.72), (3.48, 1.06))
    say(c, CX - 0.52, 0.16, "artery", pos="left")
    say(c, CX + 0.52, 0.16, "vein", pos="right")
    c.segment((0.22, 0.42), (1.27, 0.42), color="ink", width=1.8)
    say(c, 0.745, 0.27, "5 mm")
    say(c, W - 0.02, 0.20, "lymph out", pos="left")
    lead(c, (4.44, 0.20), (3.60, 0.36), (CX + 0.08, 0.44))
