"""M1, Chapter 13, fig:m1-13-jobs. Four jobs of helpers: a hydride, an electron pair, a group, a pull."""

import math

from _m1_13 import ENZ, RED, SUB, Mol, blob, dots, inch, ion, push, thiazole
from bhb.figlib import figure, tint


@figure("m1-13-jobs", size=(5.29, 1.95), panels=4, share=True,
        alt="Four panels. One: a six-sided ring with a positive nitrogen takes a hydrogen with two electrons, drawn as"
            " two red dots. Two: a five-sided ring with a sulfur and a positive nitrogen; a red arrow brings an"
            " electron pair into the ring. Three: a long handle with a sulfur at its end carries a group of two carbons"
            " from one plum enzyme to another. Four: a grey zinc ion with two plus signs, held by three plum arms,"
            " pulls at a water molecule.")
def draw(a, b, c, d):
    for p in (a, b, c, d):
        inch(p)
        p.path([(0.0, 0.0), (1.2, 1.3)], color=None)
    x, y, r = 0.56, 0.52, 0.24
    at = {n: (x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)))
          for n, t in (("N1", 270), ("C2", 330), ("C3", 30), ("C4", 90), ("C5", 150), ("C6", 210))}
    Mol(a, (0, 0), "; ".join(f"{n} {q[0]:.4f},{q[1]:.4f}" for n, q in at.items()) + f"; R1:R {x},{y - r - 0.24}",
        rings="N1=C2 C2-C3 C3=C4 C4-C5 C5=C6 C6-N1 N1-R1", b=1.0)
    a.label((x + 0.10, y - r - 0.03), "+", pos="center")
    a.label((0.80, 1.18), r"\mathrm{H}", pos="center", color=RED)
    dots(a, (0.70, 1.12), 225 - 45, color=RED)
    push(a, (0.67, 1.06), (0.575, 0.80), 0.05)
    a.caption = "a hydride"

    m = thiazole(b, (0.42, 0.52), r=0.23)
    b.circle((1.08, 0.75), 0.09, fill=tint(SUB, 0.5), color=SUB, width=0.8)
    dots(b, (0.95, 0.70), 200, color=RED)
    push(b, (0.90, 0.69), (m["C2"][0] + 0.03, m["C2"][1] + 0.02), 0.05)
    push(b, m.mid("C2", "N3") + (-0.03, -0.02), m["N3"] + (-0.055, -0.09), 0.06)
    b.caption = "a pair"

    blob(c, 0.22, 0.98, 0.42, 0.54)
    blob(c, 0.98, 0.30, 0.42, 0.54, notch="left")
    c.path([(0.62, 1.22), (0.54, 1.14), (0.62, 1.06), (0.54, 0.98)], color="ink", width=1.6)
    c.path([(0.54, 0.98), (0.56, 0.94)], color="ink", width=1.6)
    c.label((0.58, 0.86), r"\mathrm{S}", pos="center")
    c.path([(0.55, 0.78), (0.52, 0.69)], color=SUB, width=1.0)
    for q in ((0.51, 0.63), (0.62, 0.55)):
        c.circle(q, 0.062, fill=tint(SUB, 0.45), color=SUB, width=0.8)
    c.spline([(0.80, 1.06), (1.00, 0.95), (1.06, 0.74)], color="muted", width=1.1, arrow="->")
    c.caption = "a group"

    zn = (0.60, 0.58)
    for t in (210, 270, 330):
        u = (math.cos(math.radians(t)), math.sin(math.radians(t)))
        d.path([(zn[0] + 0.50 * u[0], zn[1] + 0.50 * u[1]), (zn[0] + 0.17 * u[0], zn[1] + 0.17 * u[1])], color=ENZ, width=3.4)
    ion(d, zn, 0.155)
    d.path([(zn[0], 0.74), (zn[0], 0.93)], color="muted", width=0.9, dash="dashed")
    w = Mol(d, (0, 0), "O1 0.60,1.02; H1 0.42,1.14; H2 0.78,1.14", rings="O1-H1 O1-H2", b=1.0)
    push(d, w["O1"] + (0.10, -0.06), (0.75, 0.72), -0.05)
    d.caption = "a pull"
