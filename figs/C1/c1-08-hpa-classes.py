"""C1, Chapter 8, fig:hpa-classes. A schematic grid of the nine proteins of lab:protein-places against the places a
cell can hold them: the endoplasmic reticulum, the Golgi apparatus, the lysosome, the membrane, outside the cell
(secreted), and the cytosol. A tick sits where the Human Protein Atlas places each protein, and a last column marks
which proteins carry a signal sequence. GOLGA2 is on the route without one: it holds the Golgi stack from outside. The locations are what the learner reads on the live website; the figure
shows the frame to fill, not fixed answers. A drawing of our own, not a plot of any file and not a copy of any
image."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_08 import CARGO, CYTO, GRAIN, MEMBRANE, NUCLEUS, TAG, cargo_dot, golgi, sac


CODE = "C1"

GENES = ["INS", "ALB", "CANX", "GOLGA2", "LAMP1", "HEXA", "GAPDH", "ACTB", "TUBB"]
PLACE = {"INS": "secreted", "ALB": "secreted", "CANX": "ER", "GOLGA2": "Golgi", "LAMP1": "lysosome",
         "HEXA": "lysosome", "GAPDH": "cytosol", "ACTB": "cytosol", "TUBB": "cytosol"}
COLS = ["ER", "Golgi", "lysosome", "membrane", "secreted", "cytosol"]
ROUTE = {"ER", "Golgi", "lysosome", "membrane", "secreted"}      # the places on the export route


@figure("c1-08-hpa-classes", size=(4.95, 3.5), alt="A grid with one row for each of nine genes and one column for each place a protein can sit: the "
            "endoplasmic reticulum, the Golgi apparatus, the lysosome, the membrane, outside the cell, and the "
            "cytosol. Each column carries a small icon of its place. A filled dot marks where the atlas puts each "
            "protein, and a last column has a tick for a protein with a signal sequence and a dash for one "
            "without. A dashed line parts the six proteins on the route from the three proteins of the cytosol and "
            "skeleton below. All on the route have a tick but GOLGA2; the three below have a dash.")
def hpa_classes(c):
    inches(c, 4.95, 3.5)
    cols = [1.02 + 0.55 * i for i in range(6)]
    signal, right = 4.45, 4.75
    heads = ["ER", "Golgi", "lysosome", "membrane", "secreted", "cytosol"]
    for i, (x, name) in enumerate(zip(cols, heads)):
        c.text((x, 3.22 if i % 2 == 0 else 3.04), name, pos="center")
        icon(c, x, 2.78, name)
    lines(c, (signal, 3.12), r"signal\\sequence")

    def row(j):
        return 2.44 - 0.235 * j - (0.1 if j > 5 else 0)
    for j, g in enumerate(GENES):
        y = row(j)
        c.segment((0.72, y), (right, y), color="light", width=0.5)
        c.text((0.0, y), g, pos="right", gap=0)
        place = PLACE[g]
        c.circle((cols[COLS.index(place)], y), 0.062, fill=CARGO, color=CARGO, width=0.8)
        if place in ROUTE and g != "GOLGA2":
            c.polyline([(signal - 0.06, y), (signal - 0.015, y - 0.05), (signal + 0.075, y + 0.06)], color=TAG, width=1.6)
        else:
            c.segment((signal - 0.05, y), (signal + 0.05, y), color="muted", width=1.2)
    cut = (row(5) + row(6)) / 2
    c.segment((0, cut), (right, cut), color="ink", width=0.8, dash="dashed")
    c.text((0.0, 2.74), "on the route", pos="right", gap=0, color="muted")
    c.text((0.0, row(8) - 0.24), "cytosol and skeleton", pos="right", gap=0, color="muted")


def icon(c, x, y, name):
    """A small picture of a place, in its colour of the chapter."""
    if name == "ER":
        line = np.stack([np.linspace(x - 0.17, x + 0.17, 20), y + 0.035 * np.sin(np.linspace(0, 6.3, 20))], axis=1)
        sac(c, line, 0.075)
    elif name == "Golgi":
        golgi(c, (x, y), 0.32, 0.17, n=3, bow=0.03)
    elif name == "lysosome":
        c.circle((x, y), 0.09, fill=tint(GRAIN, 0.35), color=GRAIN, width=0.9)
    elif name == "membrane":
        for s in (-0.03, 0.03):
            c.segment((x - 0.17, y + s), (x + 0.17, y + s), color=MEMBRANE, width=1.2)
    elif name == "secreted":
        c.circle((x - 0.05, y), 0.09, fill=CYTO, color=MEMBRANE, width=0.9)
        for q in ((0.1, 0.05), (0.14, -0.03), (0.09, -0.08)):
            cargo_dot(c, (x + q[0], y + q[1]), 0.02)
    else:
        c.circle((x, y), 0.1, fill=tint(CARGO, 0.55), color=MEMBRANE, width=0.9)
        c.circle((x + 0.01, y), 0.04, fill="white", color=NUCLEUS, width=0.6)
