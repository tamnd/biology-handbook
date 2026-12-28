"""C1, Chapter 8, fig:insulin-journey. The six steps of mech:insulin-journey, the strip of six, from the endoplasmic
reticulum to the blood. At every leg the cargo rides in a carrier, and the cut that makes insulin happens late,
inside the granule. A short flow arrow runs under each panel, so the strip reads as one road. The panels are lettered
to match the six numbered steps of the text. A drawing of our own, not to scale.

The granule is 250 nm across and its dense core 198 nm, with about 60,000 insulin molecules (asai2022)."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import (BLOOD, CARGO, CYTO, ER, FLOW, GRAIN, MEMBRANE, NUCLEUS, big_ribosome, cargo_dot, folds, golgi, grain, nucleus,
    sac, vesicle)


CODE = "C1"

PANELS = 6

GRANULE_NM = 250        # the granule is 250 nm across (asai2022)
CORE_NM = 198           # its dense core is 198 nm (asai2022)
INSULIN_PER = 60000     # about 60,000 insulin molecules per granule (asai2022)


def road(c):
    """The flow of the road under a panel: a short smooth arrow to the right."""
    c.arrow((-2.5, -2.7), (2.5, -2.7), color=FLOW, width=1.4)


@figure("c1-08-insulin-journey", size=(5.3, 2.35), alt="A strip of six panels along a cell, from the nucleus to a blood vessel. One: a ribosome feeds a chain "
            "into the endoplasmic reticulum. Two: the chain folds with three cross-links. Three: a small bag carries "
            "it to a stack of sacs. Four: it leaves the stack packed in a larger grain. Five: inside the grain the "
            "chain is cut and the pieces pack into a dark core. Six: the grain fuses with the cell membrane and "
            "empties into the vessel.")
def insulin_journey(c):
    inches(c, 5.3, 2.35)
    lo, hi = 0.62, 1.92
    # The cell runs from its nucleus at the left to the membrane at the right; the vessel is outside.
    c.polygon([(0, lo), (4.72, lo), (4.72, hi), (0, hi)], fill=CYTO, color=None)
    c.polyline([(0, hi), (4.62, hi), (4.72, hi - 0.1), (4.72, 1.4)], color=MEMBRANE, width=1.5)
    c.polyline([(0, lo), (4.62, lo), (4.72, lo + 0.1), (4.72, 1.14)], color=MEMBRANE, width=1.5)
    c.polygon([(4.88, lo), (5.18, lo), (5.18, hi), (4.88, hi)], fill=tint(BLOOD, 0.75), color=None)
    for x in (4.88, 5.18):
        c.segment((x, lo), (x, hi), color=BLOOD, width=1.0)
    t = np.linspace(-68, 68, 40)
    edge = np.stack([-0.34 + 0.52 * np.cos(np.radians(t)), 1.27 + 0.65 * np.sin(np.radians(t))], axis=1)
    c.polygon(np.vstack([edge, [(0, edge[-1][1]), (0, edge[0][1])]]), fill=tint(NUCLEUS, 0.75), color=None)
    c.polyline(edge, color=NUCLEUS, width=1.0)
    y = 1.27
    # 1 and 2: one sac of the endoplasmic reticulum.
    line = np.array([(0.3, y - 0.08), (1.0, y - 0.05), (1.72, y - 0.08)])
    sac(c, shape.spline(line), 0.42)
    big_ribosome(c, (0.55, y + 0.3), 0.15)
    c.path(shape.spline(np.array([(0.55, y + 0.2), (0.55, y + 0.06), (0.62, y - 0.04), (0.5, y - 0.12), (0.6, y - 0.2)])), color=CARGO, width=1.6)
    q = np.array([(1.26, y - 0.18), (1.52, y - 0.18), (1.6, y - 0.05), (1.45, y + 0.05), (1.24, y + 0.03), (1.2, y - 0.05), (1.5, y - 0.06)])
    for a, b in ((1.32, -0.18), (1.46, -0.18)):
        c.segment((a, y + b), (a, y - 0.055), color=GRAIN, width=1.6)
    c.path(shape.spline(q), color=CARGO, width=1.6)
    c.path([(1.33, y - 0.05), (1.33, y + 0.0), (1.44, y + 0.0), (1.44, y - 0.05)], color=GRAIN, width=1.6)
    c.arrow((0.76, y - 0.08), (1.08, y - 0.08), color=FLOW, width=1.0)
    # 3: a small bag on its way to the stack.
    c.arrow((1.78, y - 0.06), (1.95, y - 0.04), color=FLOW, width=1.0)
    vesicle(c, (2.07, y - 0.02), 0.085)
    c.arrow((2.19, y), (2.36, y), color=FLOW, width=1.0)
    # 4: the stack, seen from the side, and the new grain.
    golgi(c, (2.62, y), 0.9, 0.42, n=5, angle=-90, bow=0.08)
    c.arrow((2.86, y), (3.03, y), color=FLOW, width=1.0)
    grain(c, (3.19, y), 0.13, core=False, load=True)
    # 5: the cut; the pieces pack into a dark core.
    c.arrow((3.36, y), (3.53, y), color=FLOW, width=1.0)
    grain(c, (3.82, y), 0.24)
    c.arrow((4.1, y), (4.3, y), color=FLOW, width=1.0)
    # 6: the grain has joined the membrane and empties.
    a = np.radians(np.linspace(40, 320, 50))
    bag = np.stack([4.55 + 0.2 * np.cos(a), y + 0.2 * np.sin(a)], axis=1)
    c.polygon(np.vstack([[(4.72, 1.4)], bag, [(4.72, 1.14)]]), fill="white", color=None)
    c.polyline(np.vstack([[(4.72, 1.4)], bag, [(4.72, 1.14)]]), color=MEMBRANE, width=1.5)
    for p in ((4.5, y + 0.05), (4.56, y - 0.07), (4.66, y + 0.02), (4.79, y + 0.05), (4.8, y - 0.06), (4.97, y + 0.08), (5.06, y - 0.05),
              (4.98, y - 0.2)):
        cargo_dot(c, p, 0.03)
    for k, (x, words) in enumerate(((0.55, r"into\\the ER"), (1.4, r"folds"), (2.07, r"small\\bag"), (2.86, r"through the\\stack, packed"),
                                    (3.82, r"cut and\\dense"), (4.66, r"out to\\the blood"))):
        c.text((x, 2.08), str(k + 1), pos="center", color="accent")
        lines(c, (x, 0.3), words)
