"""M2, Chapter 6, fig:m2-06-swinging-arm. Pyruvate dehydrogenase: one arm goes round three enzymes. A drawing, not to scale."""

import numpy as np
from _m2_06 import card, diamond, disc, hexa, inch, square, tint
from bhb.figlib import figure

PANELS = 3
W, H = 1.72, 2.5
E1, E2, E3 = np.array([-0.47, 0.34]), np.array([0.0, -0.52]), np.array([0.47, 0.34])
HINGE = np.array([-0.02, -0.2])


def enzyme(c, p, a, b, name, spot):
    t = np.radians(np.linspace(0, 360, 90))
    r = 1 + 0.03 * np.sin(3 * t) + 0.02 * np.cos(5 * t)
    c.path(np.stack([p[0] + a * r * np.cos(t), p[1] + b * r * np.sin(t)], axis=1), closed=True, fill=tint("protein", 0.82), color="protein", width=0.8)
    c.label(np.asarray(p) + spot, r"\mathrm{E}_{" + name + "}", pos="center", color="protein")


def arm(c, way, at, loaded=0, open_=False):
    """The arm from its hinge along `way`; at its end two atoms of sulfur. Gives back their places."""
    c.spline(np.array([HINGE, *way]), color="protein", width=2.6, layer=4)
    c.circle(HINGE, 0.035, n=20, fill="protein", color="protein", width=0.4, layer=5)
    s1, s2 = np.asarray(at[0], float), np.asarray(at[1], float)
    if not open_:
        c.segment(s1, s2, width=1.0, layer=4)
    for s in (s1, s2):
        c.circle(s, 0.068, n=24, fill="white", color="ink", width=0.8, layer=5)
        c.label(s, r"\mathrm{S}", pos="center")
    return s1, s2


@figure(
    "m2-06-swinging-arm",
    size=(5.33, 2.65),
    alt=(
        "Three cards with the same three enzymes: E1 at the upper left, E2 below in the middle, E3 at the upper right. An arm is"
        " fixed on E2 and has two sulfur atoms at its end. Card 1: the arm reaches to E1. Pyruvate with one open and two full discs"
        " comes in, carbon dioxide with the open disc goes out, and the two full discs hang on one sulfur. Card 2: the arm is bent"
        " back to E2, and the two full discs pass to a hexagon, coenzyme A. Card 3: the arm reaches to E3, a diamond for FAD"
        " stands in E3, and an open square for NAD becomes a full one for NADH."
    ))
def swinging(c):
    inch(c)
    for k, title in enumerate(("load", "hand over", "reset")):
        X = np.array([(W + 0.06) * k, 0.0])
        card(c, X[0] - W / 2, -1.2, X[0] + W / 2, -1.2 + H)
        c.text(X + (0, 1.15), r"\textbf{" + str(k + 1) + "}~" + title)

        def q(p, X=X):
            return np.asarray(p, float) + X

        global HINGE
        HINGE = q((-0.02, -0.2))
        enzyme(c, q(E1), 0.3, 0.27, "1", (-0.08, 0.1) if k == 0 else (0, 0))
        enzyme(c, q(E2), 0.36, 0.33, "2", (0, -0.1))
        enzyme(c, q(E3), 0.3, 0.27, "3", (0.08, 0.12) if k == 2 else (0, 0))
        if k == 0:
            arm(c, [q((-0.12, 0.02)), q((-0.22, 0.1))], (q((-0.27, 0.16)), q((-0.13, 0.22))), open_=True)
            a, b = q((-0.41, 0.2)), q((-0.55, 0.26))
            c.segment(q((-0.27, 0.16)), a, width=1.0, layer=4)
            c.segment(a, b, width=1.0, layer=4)
            disc(c, a, "accent", 0.05)
            disc(c, b, "accent", 0.05)
            y = 0.86
            for i, tone in enumerate((None, "accent", "accent")):
                disc(c, q((-0.72 + 0.12 * i, y)), tone, 0.05)
            c.text(q((-0.38, y)), "pyruvate", pos="right", gap=0)
            c.path([q((-0.6, y - 0.08)), q((-0.55, 0.62))], width=1.0, arrow="->")
            c.path([q((-0.72, 0.13)), q((-0.72, -0.2))], width=1.0, arrow="->")
            disc(c, q((-0.72, -0.3)), None, 0.05)
            c.label(q((-0.64, -0.3)), r"\mathrm{CO_{2}}", pos="right", gap=0)
        elif k == 1:
            arm(c, [q((-0.16, 0.0)), q((-0.02, 0.12)), q((0.12, 0.0)), q((0.13, -0.16))], (q((0.13, -0.22)), q((0.27, -0.18))), open_=True)
            hexa(c, q((0.62, -0.86)), r=0.1, word=None)
            for i in (0, 1):
                disc(c, q((0.62 - 0.17 - 0.12 * i, -0.86)), "accent", 0.05)
            c.segment(q((0.33, -0.86)), q((0.52, -0.86)), width=1.0, layer=4)
            c.text(q((0.0, -1.06)), "acetyl-CoA")
            c.path([q((0.17, -0.33)), q((0.33, -0.76))], width=1.0, arrow="->", color="accent")
        else:
            arm(c, [q((0.08, 0.02)), q((0.17, 0.1))], (q((0.2, 0.15)), q((0.08, 0.24))))
            diamond(c, q((0.47, 0.26)), full=False, r=0.08, word=None)
            c.path([q((0.29, 0.18)), q((0.38, 0.23))], width=1.0, arrow="->", color="ink", layer=6)
            square(c, q((0.62, 0.86)), full=False, r=0.055, word="left")
            square(c, q((0.62, -0.3)), r=0.055, word="below")
            c.path([q((0.62, 0.77)), q((0.62, 0.62))], width=1.0, arrow="->")
            c.path([q((0.62, 0.05)), q((0.62, -0.2))], width=1.0, arrow="->")
