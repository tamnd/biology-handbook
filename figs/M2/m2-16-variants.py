"""M2, Chapter 16, fig:m2-16-variants. Two roads from glucose to pyruvate, and the cycle closed and open."""

import numpy as np
from _m2_16 import inch, lines, turn
from bhb.figlib import figure

S = 0.17


def row(c, x, y, n, fill="ink"):
    """n carbon atoms in a row, with the middle at x."""
    pts = [(x + S * (k - (n - 1) / 2), y) for k in range(n)]
    c.segment(pts[0], pts[-1], width=1.0, layer=2)
    for p in pts:
        c.circle(p, 0.06, n=24, fill=fill, color="ink", width=0.8, layer=5)


def road(c, x, name, paid, made, both, net):
    lines(c, (x, 3.2), name)
    row(c, x, 2.72, 6)
    c.arrow((x, 2.6), (x, 2.12), width=1.2)
    c.label((x + 0.07, 2.36), paid, pos="right", color="accent")
    l, r = x - 0.42, x + 0.42
    row(c, l, 1.92, 3)
    row(c, r, 1.92, 3)
    for p in (l, r):
        if p == l and not both:
            continue
        c.arrow((p, 1.8), (p, 1.16), width=1.2)
        c.label((p + 0.06, 1.48), made, pos="right")
    if not both:
        c.text((l, 1.68), "pyruvate")
    row(c, r, 0.98, 3)
    c.text((r, 0.77), "pyruvate")
    if both:
        row(c, l, 0.98, 3)
        c.text((l, 0.77), "pyruvate")
    c.label((x, 0.42), net, pos="center", color="accent")


def ring(c, x, y, closed, r=0.4):
    c.circle((x, y + r), 0.0, n=8, width=0.1)
    if closed:
        for a in (80, -10, -100, -190):
            turn(c, x, y, r, a, a - 72, width=1.6)
    else:
        turn(c, x, y, r, 80, -62, width=1.6)
        turn(c, x, y, r, 100, 242, width=1.6, dash="densely dashed")
    c.arrow((x, y + r + 0.42), (x, y + r + 0.08), width=1.2)
    for a in (90,):
        p = np.array([x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a))])
        c.circle(p, 0.05, n=20, fill="ink", width=0.6, layer=6)


@figure(
    "m2-16-variants",
    size=(5.35, 3.45),
    alt=(
        "(a) Two roads from glucose to pyruvate, drawn with carbon atoms. In glycolysis 2 ATP are paid, six carbons become two equal"
        " halves, and each half makes 2 ATP on its way to pyruvate: a gain of 2 ATP. In the Entner-Doudoroff path 1 ATP is paid, one"
        " half is pyruvate at once, and only the other half makes 2 ATP: a gain of 1 ATP. (b) Two rings: a closed citric acid cycle"
        " with arrows clockwise, and an open one with one full and one dashed arc that run apart from the top."
    ))
def variants(c):
    inch(c)
    road(c, 0.72, "(a)~glycolysis", r"-2\,\mathrm{ATP}", r"+2", True, r"-2+4=2\ \mathrm{ATP}")
    road(c, 2.55, "Entner-Doudoroff", r"-1\,\mathrm{ATP}", r"+2", False, r"-1+2=1\ \mathrm{ATP}")
    c.segment((3.62, 0.3), (3.62, 3.3), color="light", width=0.8)
    lines(c, (4.55, 3.2), "(b)~the cycle")
    ring(c, 4.55, 2.28, True)
    c.text((4.55, 1.74), "closed")
    ring(c, 4.55, 0.72, False)
    lines(c, (4.55, 0.13), "two open branches")
