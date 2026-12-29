"""M2, Chapter 10, fig:m2-10-carbon-one-leaves. The first part of the path in four panels."""

import math

import numpy as np
from _m2_10 import RED, both, carbon, chain, inch, lines, phos, square
from bhb.figlib import BACK, figure

PANELS = 4


@figure("m2-10-carbon-one-leaves", size=(5.29, 3.2),
        alt="Four panels from left to right with discs for the carbons 1 to 6 and a small disc P for the phosphate. One: a"
            " ring of glucose 6-phosphate; a hydrogen goes from carbon 1 to a square, NADPH. Two: water opens the ring to a"
            " chain, 6-phosphogluconate. Three: a second square fills, and carbon 1 leaves as carbon dioxide. Four: a chain"
            " of five carbons with a double arrow to ribose 5-phosphate and to xylulose 5-phosphate.")
def draw(c):
    inch(c)
    # 1, the ring
    m = np.array([0.52, 1.42])
    at = {n: m + 0.31 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
          for n, a in ((1, 0), (2, -60), (3, -120), (4, 180), (5, 120), ("O", 60))}
    c.path([at[1], at[2], at[3], at[4], at[5], at["O"]], closed=True, color="ink", width=1.1, layer=BACK)
    six = at[5] + (-0.05, 0.27)
    top = six + (-0.02, 0.24)
    c.path([at[5], six, top], color="ink", width=1.1, layer=BACK)
    phos(c, top)
    carbon(c, six, 6)
    for n in range(1, 6):
        carbon(c, at[n], n)
    c.circle(at["O"], 0.085, fill="white", color=None)
    c.label(at["O"], r"\mathrm{O}", pos="center")
    h = at[1] + (0.20, 0.10)
    c.path([at[1], h], color=RED, width=1.1, layer=BACK)
    c.circle(h, 0.045, fill=RED, color=RED, width=0.6)
    c.spline([h + (0.02, 0.09), (1.09, 1.95), (0.98, 2.24)], color=RED, width=1.2, arrow="->")
    square(c, (0.96, 2.36), cut=True, word="above")
    lines(c, (0.52, 0.42), r"glucose|6-phosphate")
    # 2, the chain
    a = chain(c, 1.98, 2.20, range(1, 7))
    c.label(a[0] + (0.09, 0.0), r"\mathrm{COO^-}", pos="right", gap=1)
    c.label((1.52, 2.46), r"\mathrm{H_2O}", pos="center")
    c.spline([(1.56, 2.36), (1.64, 2.22), (1.84, 2.20)], color="muted", width=1.2, arrow="->")
    lines(c, (1.98, 0.42), "6-phospho-|gluconate")
    # 3, carbon 1 leaves
    b = chain(c, 3.26, 1.965, range(2, 7))
    one = np.array([3.44, 2.40])
    carbon(c, one, 1, dark=True)
    c.label(one + (0.09, 0.0), r"\mathrm{CO_2}", pos="right", gap=1)
    c.path([b[0], one], color="muted", width=1.0, dash="dashed", layer=BACK)
    square(c, (2.86, 2.36), cut=True, word="above")
    c.circle(b[1] + (-0.19, 0.05), 0.045, fill=RED, color=RED, width=0.6)
    c.path([b[1], b[1] + (-0.19, 0.05)], color=RED, width=1.1, layer=BACK)
    c.spline([b[1] + (-0.22, 0.13), (2.92, 2.00), (2.86, 2.25)], color=RED, width=1.2, arrow="->")
    lines(c, (3.26, 0.42), "ribulose|5-phosphate")
    # 4, a shift or a flip
    d = chain(c, 4.24, 1.965, range(2, 7))
    both(c, d[1] + (0.17, 0.06), (4.62, 2.02))
    both(c, d[4] + (0.17, 0.10), (4.62, 1.20))
    lines(c, (4.90, 2.24), "ribose|5-phosphate")
    lines(c, (4.88, 0.86), "xylulose|5-phosphate")
    # the way from one to the next
    for x0, x1, y in ((1.16, 1.64, 1.42), (2.22, 2.72, 1.42), (3.52, 3.98, 1.42)):
        c.arrow((x0, y), (x1, y), color="ink", width=1.3) if x0 < 3.5 else c.path([(x0, y), (x1, y)], color="muted", width=1.0, dash="dashed")
    for k, x in enumerate((0.52, 1.98, 3.26, 4.24)):
        c.label((x, 2.86), str(k + 1), pos="center")
