"""E4, Chapter 8, fig:e4-08-opening-plate (index.md). A piece of sea floor of the Late Ordovician, about 450 million years ago.

The animals are those of the rocks round Cincinnati, after the group descriptions of the Kentucky Geological Survey pages on
Ordovician fossils: branched colonies of moss animals, ribbed lamp shells, sea lilies, horn corals, trilobites and straight
nautiloids. The shells, skeletons and covers are found; the soft parts (the arms of the nautiloid and of the coral, the
feelers of the trilobite) and the place of each animal are restored."""

import numpy as np

from _e4_08 import MUD, SEA, W, arms, bar, cone, curve, hash_layer, horn_coral, lamp_shell, moss, sea_lily, trilobite_side
from bhb.figlib import figure

H = 3.5


@figure("e4-08-opening-plate", size=(W, H), aspect="equal",
        alt="A muddy sea floor with branched moss animals, lamp shells, a sea lily, a trilobite and a horn coral, a straight shelled animal in the water above, and a layer of broken shells below.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.60), (W, 0.60), (W, H), (0, H)], fill=SEA, color=None)
    top = curve([(0, 0.98), (0.8, 1.03), (1.7, 0.97), (2.7, 1.01), (3.7, 0.95), (4.6, 1.01), (W, 0.98)], 14)
    ground = lambda x: float(np.interp(x, top[:, 0], top[:, 1]))                     # noqa: E731
    moss(c, 0.50, ground(0.52) - 0.10, 1.18, width=0.9)
    moss(c, 1.27, ground(1.2) - 0.08, 0.66, width=0.9, flip=True)
    horn_coral(c, 4.80, ground(4.8) - 0.14, 0.82, turn=4, width=0.9)
    c.polygon(np.vstack([top, [(W, 0.36), (0, 0.36)]]), fill=MUD, color=None)
    sea_lily(c, (2.42, ground(2.42) - 0.01), (2.50, 2.22), 0.95, sway=-0.06, width=0.8, step=0.052)
    c.path(top, color="ink", width=1.0)
    for x, s, t in ((1.70, 0.32, -14), (2.03, 0.27, 12), (1.87, 0.36, 2)):
        lamp_shell(c, x, ground(x) - 0.005, s, t, width=0.8)
    trilobite_side(c, 3.55, ground(3.55) - 0.015, 0.92, width=0.9)
    tip, end = (3.42, 3.36), (3.86, 1.98)
    cone(c, tip, end, 0.34, bands=13, width=0.9)
    arms(c, end[0] + 0.012, end[1] - 0.04, 0.36, turn=-72.3, n=7, width=0.7)
    hash_layer(c, 0.08, W - 0.08, 0.44, 0.74, 125, "hash", 0.13)
    bar(c, 0.12, 1.12, 0.22, "5 cm")
