"""L1, Chapter 11, fig:l1-11-keystone-plot (04-a-small-part-with-a-large-effect.md). The effect of taking a species out
against its share of the living weight, after an idea of Power and others (1996). The four dots are made-up species of the
table in the text (A, B, C) and a fourth one (D)."""

import numpy as np

from _l1_11 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
DOTS = {"A": (0.5, 0.5), "B": (0.02, 0.5), "C": (0.02, 0.02), "D": (0.4, 0.1)}


@figure("l1-11-keystone-plot", size=(W, H), aspect="auto",
        alt="A graph with the share of the living weight along the bottom, from 0.001 to 1 in steps of ten, and the effect of taking a species out up the side. A curve marks where both"
            " are equal. Upper left: keystone. Upper right: dominant. Dots: A at 0.5 and 0.5 on the curve, B at 0.02 and 0.5 far above it, C at 0.02 and 0.02 on it, D at 0.4 and 0.1"
            " below it.")
def keystone_plot(c):
    c.view(-3.62, 0.22, -0.24, 1.17)
    x = np.linspace(-3, 0, 120)
    y = 10 ** x
    edge = -1.0
    c.polygon([(-3, 0.25), (edge, 0.25), (edge, 1.0), (-3, 1.0)], fill=tint("accent", 0.84), color=None)
    c.polygon([(edge, 0.25), *[(u, 10 ** u) for u in np.linspace(np.log10(0.25), 0, 40)], (0, 1.0), (edge, 1.0)], fill=tint("muted", 0.84), color=None)
    c.path(np.stack([x, y], axis=1), color="ink", width=1.3)
    frame(c, (-3, 0), (0, 1), "share of the living weight", "share that is lost when the species goes", xticks=(-3, -2, -1, 0), yticks=(0, 0.5, 1),
          xticklabels=("0.001", "0.01", "0.1", "1"), over=(0.03, 0.05))
    c.text((-2.32, 0.80), "\\strut keystone", color="accent")
    c.text((-2.32, 0.70), "\\strut small share, large effect")
    c.text((-0.60, 0.90), "\\strut dominant")
    c.text((-2.36, 0.115), "\\strut rare, little effect", color="mutedtext")
    c.text((-0.22, 0.265), "\\strut common,", color="mutedtext")
    c.text((-0.22, 0.190), "\\strut little effect", color="mutedtext")
    c.segment((-0.55, 0.56), (-0.365, 0.44), color="ink", width=0.6)
    c.text((-0.65, 0.61), "\\strut effect = share", color="ink")
    for name, (p, q) in DOTS.items():
        u = np.log10(p)
        c.point((u, q), r=3.0, color="accent" if name == "B" else "ink")
        dx, dy = {"A": (0.09, -0.01), "B": (0.09, 0.0), "C": (0.0, 0.065), "D": (-0.09, 0.0)}[name]
        c.text((u + dx, q + dy), f"\\strut {name}", pos="center")
