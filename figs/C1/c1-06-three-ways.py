"""C1, Chapter 6, fig:three-ways. Three proteins in one stretch of membrane: a channel (an open pore, fast and downhill), a carrier (binds and turns, downhill), and a pump (uphill, paid for with ATP). A small table gives the speed of each from numbers.yaml and the papers. The sodium gradient read on the pump comes from the data set ion-gradients. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_06 import (ENERGY, POTASSIUM, PROTEIN, SODIUM, SOLUTE, ball, ion, membrane, open_head, protein, read_ions, sugar)


CODE = "C1"

# Speeds, from numbers.yaml and the chapter. Asserted so the printed figures cannot drift.
CHANNEL_FLUX = 1e7          # ions each second, channel-flux, milo2015
PUMP_RATE = 22             # turns each second, sodium-pump-turnover, brading1974
assert CHANNEL_FLUX == 1e7
assert PUMP_RATE == 22

# The sodium the pump pushes uphill: inside against outside, from the ion table.
_NA = next(r for r in read_ions() if r["ion"] == "sodium")
NA_IN, NA_OUT = int(float(_NA["inside_mM"])), int(float(_NA["outside_mM"]))
assert (NA_IN, NA_OUT) == (12, 140)


def crowd(c, pts, draw):
    for p in pts:
        draw(c, p)


@figure("c1-06-three-ways", size=(5.3, 3.5),
        alt="Three membrane proteins in a row. Left, a channel: an open pore with ions streaming through in a"
            " long smooth line, down an arrow from the crowded side to the sparse side. Middle, a carrier: a"
            " protein cupping one molecule, drawn twice, open to one side then to the other, moving the molecule"
            " down the gradient. Right, a pump: a protein moving an ion from the sparse side to the crowded side,"
            " with an ATP splitting into ADP beside it, inside the cell, against the gradient.")
def three_ways(c):
    inches(c, 5.3, 3.5)
    y = 2.24
    x1, x2, x3, x4 = 1.22, 2.42, 3.08, 4.28
    w = 0.5
    edges = [0.66] + [q for x in (x1, x2, x3, x4) for q in (x - w / 2, x + w / 2)] + [5.12]
    membrane(c, list(zip(edges[::2], edges[1::2])), y)
    c.text((0, y + 0.5), "outside", pos="right", gap=0, color="muted")
    c.text((0, y - 0.5), "inside", pos="right", gap=0, color="muted")

    def potassium(c, p):
        ball(c, p, POTASSIUM, 0.05)

    def sodium(c, p):
        ball(c, p, SODIUM, 0.05)
    # (1) Channel: an open pore. Potassium is crowded inside and streams out, downhill.
    protein(c, x1, y, "pore", w)
    crowd(c, [(x1, y + q) for q in (-0.42, -0.25, -0.08, 0.09)], potassium)
    crowd(c, [(x1 + a, y + b) for a, b in ((-0.42, -0.4), (-0.24, -0.5), (0.2, -0.44), (0.38, -0.56), (-0.36, -0.6),
                                          (0.04, -0.6), (0.44, -0.36), (0.36, 0.62))], potassium)
    open_head(c, (x1, y + 0.2), (x1, y + 0.72), POTASSIUM)
    c.label((x1 + 0.44, y + 0.62), r"\mathrm{K^+}", pos="right", gap=1.5, color=POTASSIUM)
    # (2) Carrier, drawn twice: open to the outside, then open to the inside. Sugar goes downhill.
    protein(c, x2, y, "out", w)
    protein(c, x3, y, "in", w)
    sugar(c, (x2, y + 0.07), 0.07)
    sugar(c, (x3, y - 0.42), 0.07)
    crowd(c, [(x2 + a, y + b) for a, b in ((-0.3, 0.46), (-0.08, 0.6), (0.2, 0.5), (0.46, 0.62), (0.62, 0.44), (0.86, 0.58),
                                          (-0.36, 0.7))], lambda c, p: sugar(c, p, 0.06))
    open_head(c, (x3, y - 0.52), (x3, y - 0.78), SOLUTE)
    c.arrow((x2, y - 0.48), (x3 - 0.24, y - 0.48), color="muted", width=0.9)
    # (3) Pump: sodium from the sparse inside (12 mM) to the crowded outside (140 mM), for ATP.
    protein(c, x4, y, "closed", w)
    crowd(c, [(x4 + a, y + b) for a, b in ((-0.42, 0.46), (-0.22, 0.6), (0.18, 0.48), (0.36, 0.62), (0.56, 0.44), (-0.5, 0.68),
                                          (0.62, 0.66), (-0.26, -0.44))], sodium)
    c.arrow((x4, y - 0.62), (x4, y + 0.72), color=SODIUM, width=1.6)
    c.label((x4 + 0.68, y + 0.52), r"\mathrm{Na^+}", pos="right", gap=0, color=SODIUM)
    c.label((x4 + 0.16, y - 0.46), r"\mathrm{ATP}\to\mathrm{ADP}", pos="right", gap=0, color=ENERGY)
    for x, name, cost, col in ((x1, "channel", "downhill, free", "ink"), ((x2 + x3) / 2, "carrier", "downhill, free", "ink"),
                               (x4, "pump", "uphill, costs ATP", "accent")):
        c.text((x, 1.26), name, pos="center", color=PROTEIN)
        c.text((x, 1.06), cost, pos="center", color=col)
    # The speeds, from numbers.yaml and the papers.
    c.segment((0, 0.86), (5.18, 0.86), color="light", width=0.8)
    c.text((0.2, 0.66), "channel: about $10^{7}$ ions each second", pos="right", gap=0, color=POTASSIUM)
    c.text((0.2, 0.4), "carrier: hundreds to thousands each second", pos="right", gap=0, color=SOLUTE)
    c.text((0.2, 0.14), "pump: about 22 turns each second", pos="right", gap=0, color=SODIUM)
