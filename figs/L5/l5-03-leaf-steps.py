"""L5, Chapter 3, fig:l5-03-leaf-steps (02-a-leaf-in-five-steps.md). One hibiscus leaf in five steps: width 0.6 of the length, widest at one third."""

import numpy as np

from _l5_03 import CODE, HIBISCUS, LEAF, UNDER, bar, edge, half, hibiscus, put, say, w  # noqa: F401
from bhb.figlib import figure

PANELS = 5           # one panel for each step of mech:l5-03-five-steps
X, Y, S = 0.5, 0.52, 1.10


@figure("l5-03-leaf-steps", size=(w(1), 2.12), panels=5,
        alt="Five panels with the same leaf. Panel 1, outline: a pale outline round a straight thin line. Panel 2, proportions: the line is marked in five equal parts, and a "
            "cross line three parts long stands at the widest place, one third of the way up. Panel 3, parts: stalk, three main veins from one place, side veins, and teeth on "
            "the upper part of the edge. Panel 4, words: two arrows with the letters a and b point to the edge and to the veins, and a bar stands below. Panel 5, colour: one "
            "half of the leaf is light grey and the other half is dark, with the letters c and d.")
def leaf_steps(p1, p2, p3, p4, p5):
    q = put(X, Y, S)
    for p in (p1, p2, p3, p4, p5):
        p.view(0, 1, 0, 1.75)
    for p in (p1, p2):
        hibiscus(p, q, 1.0, teeth=False, veins=False, color="muted", width=1.3, stalk=False)
        p.path(q([(0, 0), (0, 1)]), color="muted", width=0.8)
    at = lambda a, b: tuple(q([(a, b)])[0])
    p2.path([at(0, 0), at(0, 1)], color="accent", width=1.8)
    for i in range(6):
        p2.path([at(-0.035, i / 5), at(0.035, i / 5)], color="accent", width=1.6)
    p2.path([at(-0.30, 0.33), at(0.30, 0.33)], color="accent", width=1.8)
    for i in range(4):
        p2.path([at(-0.30 + 0.2 * i, 0.295), at(-0.30 + 0.2 * i, 0.365)], color="accent", width=1.6)
    hibiscus(p3, q)
    hibiscus(p4, q)
    p4.arrow((0.90, 0.26), at(0.265, 0.17), color="accent", width=1.4)
    say(p4, 0.93, 0.17, r"\textit{a}")
    p4.arrow((0.10, 0.26), at(-0.03, 0.03), color="accent", width=1.4)
    say(p4, 0.07, 0.17, r"\textit{b}")
    bar(p4, 0.36, 0.10, 0.275)
    right = edge(HIBISCUS, 0.34, 0.95, 8, 0.026)
    hibiscus(p5, q)
    p5.polygon(q(np.vstack([right * [-1, 1], [(0, 0)]])), fill=UNDER, color="ink", width=1.0)
    p5.polygon(q(np.vstack([right, [(0, 0)]])), fill=LEAF, color="ink", width=1.0)
    hibiscus(p5, q, 1.0, fill=None)
    say(p5, 0.12, 0.40, r"\textit{c}")
    say(p5, 0.88, 0.40, r"\textit{d}")
    for p, name in ((p1, "outline"), (p2, "proportions"), (p3, "parts"), (p4, "words"), (p5, "colour")):
        p.caption = name
    assert abs(2 * half(HIBISCUS)(0.33) - 0.60) < 0.005
