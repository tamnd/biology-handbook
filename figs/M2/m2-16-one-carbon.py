"""M2, Chapter 16, fig:m2-16-one-carbon. One carbon atom of glucose, to the air and back into a leaf."""

import numpy as np
from _m2_16 import bend, carbon, carbons, inch, leaf, lines
from bhb.figlib import bio, figure


@figure(
    "m2-16-one-carbon",
    size=(5.35, 3.5),
    alt=(
        "A round way in the direction of the clock. Lower left: glucose as six carbon discs in a row, number 3 full. Left: pyruvate"
        " with carbon 3 at its end, then the full disc between two oxygen atoms as carbon dioxide beside a person who breathes out."
        " Top: the full disc in the air. Right: a leaf; then 3-phosphoglycerate, a row of three discs with the full one at the end."
        " Bottom: a new sugar of six discs with number 3 full, and an arrow back to glucose."
    ))
def one(c):
    inch(c)
    carbons(c, 0.15, 0.55, (1, 2, 3, 4, 5, 6), hot=(3,), step=0.22)
    lines(c, (0.7, 0.24), "glucose in a meal")
    carbons(c, 0.15, 1.45, (3, 2, 1), hot=(3,), step=0.22)
    c.text((0.37, 1.72), "pyruvate")
    c.arrow((0.37, 0.75), (0.37, 1.24), width=1.2)
    bio.person(c, at=(1.55, 0.95), long=1.35)
    air = [(0.95, 2.62), (2.62, 2.98), (4.25, 2.62)]
    for p in air:
        for s in (-1, 1):
            c.segment((p[0] + s * 0.035, p[1] + 0.03), (p[0] + s * 0.22, p[1] + 0.03), width=1.0, layer=2)
            c.segment((p[0] + s * 0.035, p[1] - 0.03), (p[0] + s * 0.22, p[1] - 0.03), width=1.0, layer=2)
            c.circle((p[0] + s * 0.24, p[1]), 0.085, n=24, fill="white", width=0.9, layer=4)
            c.label((p[0] + s * 0.24, p[1]), r"\mathrm{O}", pos="center")
        carbon(c, p, "", True)
    bend(c, (0.3, 1.9), (0.62, 2.5), 0.08, color="accent", width=1.4)
    bend(c, (1.35, 2.72), (2.2, 2.96), 0.05, color="accent", width=1.4)
    bend(c, (3.04, 2.96), (3.85, 2.72), 0.05, color="accent", width=1.4)
    lines(c, (2.62, 3.3), "years in the air")
    lines(c, (2.62, 2.5), "out with the breath, in with the light", color="muted")
    leaf(c, 3.35, 1.78, 1.25, 12)
    bend(c, (4.42, 2.5), (4.32, 2.2), 0.03, color="accent", width=1.4)
    c.arrow((4.67, 1.62), (4.67, 1.36), width=1.2)
    carbons(c, 4.45, 1.2, (3, 2, 1), hot=(3,), step=0.22)
    lines(c, (4.55, 0.95), "3-phosphoglycerate")
    c.arrow((4.67, 0.84), (4.67, 0.66), width=1.2)
    carbons(c, 3.95, 0.52, (1, 2, 3, 4, 5, 6), hot=(3,), step=0.22)
    lines(c, (4.5, 0.22), "sugar in the leaf")
    c.arrow((3.75, 0.52), (1.5, 0.52), width=1.2, color="accent")
    lines(c, (2.75, 0.32), "bread, rice, fruit")
