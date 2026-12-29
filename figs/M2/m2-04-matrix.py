"""M2, Chapter 4, fig:m2-04-matrix. The stoichiometric matrix of glycolysis: full round +1, open round -1."""

import csv
from pathlib import Path

from _m2_04 import BACK, inch, tint
from bhb.figlib import figure

ROWS = list(csv.reader(open(Path(__file__).parents[2] / "data/M2/glycolysis-balance/extract/matrix.csv")))[1:]
FORMULAS = {"ATP": r"\mathrm{ATP}", "ADP": r"\mathrm{ADP}", "NAD+": r"\mathrm{NAD^{+}}", "NADH": r"\mathrm{NADH}",
            "H+": r"\mathrm{H^{+}}"}
PATH = 11            # the substances of the path come first, then the carriers and the small ones
X, DX, DY = 1.98, 0.29, 0.1735


@figure("m2-04-matrix", size=(5.0, 3.55), alt="A table of 18 substances and ten steps. Full rounds mark what a step"
        " makes and open rounds what it uses. The path forms a staircase.")
def draw(c):
    inch(c)
    right, bottom = X + 9.6 * DX, -(len(ROWS) - 0.5) * DY - 0.07
    for k in range(10):
        c.text((X + k * DX, 0.5 * DY + 0.075), str(k + 1), pos="center")
        if k % 2 == 0:
            c.path([(X + (k - 0.5) * DX, 0.5 * DY), (X + (k + 0.5) * DX, 0.5 * DY), (X + (k + 0.5) * DX, bottom),
                    (X + (k - 0.5) * DX, bottom)], closed=True, fill=tint("ink", 0.94), color=tint("ink", 0.94),
                   width=0.1, layer=BACK)
    c.text((0, 0.5 * DY + 0.075), "step", pos="right", gap=0)
    for i, (name, *values) in enumerate(ROWS):
        y = -i * DY - (0.07 if i >= PATH else 0)
        if name in FORMULAS:
            c.label((0, y), FORMULAS[name], pos="right", gap=0)
        else:
            c.text((0, y), name, pos="right", gap=0)
        color = "series1" if i < PATH else {"ATP": "energy", "ADP": "energy"}.get(name, "ink")
        for k, v in enumerate(values):
            if v != "0":
                c.circle((X + k * DX, y), 0.058, fill=color if v == "1" else "white", color=color, width=1.2)
    for y in (0.5 * DY, -(PATH - 0.5) * DY - 0.035, bottom):
        c.path([(0, y), (right, y)], color="muted", width=0.7)
