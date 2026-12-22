"""C1, Chapter 8, fig:hpa-classes. A schematic grid of the nine proteins of lab:protein-places against the places a
cell can hold them: the endoplasmic reticulum, the Golgi apparatus, the lysosome, the membrane, outside the cell
(secreted), and the cytosol. A tick sits where the Human Protein Atlas places each protein, and a last column marks
which proteins carry a signal sequence. The locations are what the learner reads on the live website; the figure
shows the frame to fill, not fixed answers. A drawing of our own, not a plot of any file and not a copy of any
image."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_08 import CARGO, ER, GOLGI, GRAIN, MEMBRANE, RIBO, TAG

CODE = "C1"

GENES = ["INS", "ALB", "CANX", "GOLGA2", "LAMP1", "HEXA", "GAPDH", "ACTB", "TUBB"]
PLACE = {"INS": "secreted", "ALB": "secreted", "CANX": "ER", "GOLGA2": "Golgi", "LAMP1": "lysosome",
         "HEXA": "lysosome", "GAPDH": "cytosol", "ACTB": "cytosol", "TUBB": "cytosol"}
COLS = ["ER", "Golgi", "lysosome", "membrane", "secreted", "cytosol"]
ROUTE = {"ER", "Golgi", "lysosome", "membrane", "secreted"}      # the places on the export route

CW, RH = 2.0, 1.25


def colx(i):
    return i * CW


def rowy(j):
    return -j * RH


@figure("c1-08-hpa-classes", size=(WIDE, 3.2), aspect="auto",
        alt="A grid with one row for each of nine genes and one column for each place a protein can sit: the "
            "endoplasmic reticulum, the Golgi apparatus, the lysosome, the membrane, outside the cell, and the "
            "cytosol. Each column carries a small icon of its place. A filled dot marks where the atlas puts each "
            "protein, and a last column ticks the proteins that carry a signal sequence. A dashed line parts the "
            "proteins on the route, which carry the signal, from the cytosol and skeleton proteins below, which do "
            "not.")
def hpa_classes(c):
    nloc = len(COLS)
    sigx = colx(nloc) + 0.4

    # column headers: a small icon and the name of each place, and the signal-sequence column.
    # the names sit at two heights, so the wider ones do not run into each other
    for i, name in enumerate(COLS):
        icon(c, colx(i), 1.4, name)
        c.text((colx(i), 2.4 if i % 2 == 0 else 3.1), name, pos="center")
    c.text((sigx, 2.4), "signal sequence", pos="center")

    # faint guides and the gene names on the left
    for j, g in enumerate(GENES):
        y = rowy(j)
        c.segment((-1.4, y), (sigx + 0.8, y), color="light", width=0.4)
        c.text((-2.2, y), g, pos="left")
        place = PLACE[g]
        cx = colx(COLS.index(place))
        tick(c, (cx, y))
        on_route = place in ROUTE
        c.circle((sigx, y), 0.28, fill=tint(TAG, 0.3) if on_route else "white",
                 color=TAG if on_route else "mutedtext", width=0.8)
        if on_route:
            c.label((sigx, y), r"\checkmark", pos="center", color=TAG)

    # the line that parts the route proteins from the cytosol and skeleton proteins. the two group
    # names sit above the top group and below the bottom group, clear of the gene names
    ysep = (rowy(5) + rowy(6)) / 2
    c.segment((-3.0, ysep), (sigx + 0.8, ysep), color="ink", width=0.8, dash="dashed")
    c.text((-2.2, rowy(0) + 0.95), "on the route", pos="left")
    c.text((-2.2, rowy(8) - 0.95), "cytosol and skeleton", pos="left")


def tick(c, at):
    """The stain, where the atlas places a protein: a rust-red filled dot."""
    c.circle(at, 0.32, fill=tint(CARGO, 0.25), color=CARGO, width=0.9)
    c.label(at, r"\checkmark", pos="center", color=CARGO)


def icon(c, x, y, name):
    """A tiny icon of a place, drawn in its chapter colour."""
    if name == "ER":
        s = np.linspace(0, 1, 20)
        c.polyline(np.stack([x - 0.5 + s, y + 0.3 * np.sin(4 * np.pi * s)], axis=1), color=ER, width=0.8)
    elif name == "Golgi":
        for k in range(3):
            c.segment((x - 0.5, y - 0.2 + k * 0.2), (x + 0.5, y - 0.2 + k * 0.2), color=GOLGI, width=0.8)
    elif name == "lysosome":
        c.circle((x, y), 0.4, fill=tint(GRAIN, 0.4), color="mutedtext", width=0.7)
    elif name == "membrane":
        c.segment((x - 0.5, y + 0.1), (x + 0.5, y + 0.1), color=MEMBRANE, width=1.4)
        c.segment((x - 0.5, y - 0.1), (x + 0.5, y - 0.1), color=MEMBRANE, width=1.4)
    elif name == "secreted":
        c.circle((x, y), 0.35, color=MEMBRANE, width=0.6)
        c.circle((x + 0.55, y + 0.1), 0.12, fill=tint(CARGO, 0.3), color=CARGO, width=0.4)
    elif name == "cytosol":
        rs = np.random.default_rng(2)
        for _ in range(7):
            p = (x, y) + rs.uniform(-0.45, 0.45, 2)
            c.circle(p, 0.08, fill=tint(RIBO, 0.4), color=RIBO, width=0.3)
