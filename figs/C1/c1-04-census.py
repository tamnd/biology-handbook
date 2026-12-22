"""C1, Chapter 4, fig:census. The count of each kind in one E. coli cell, on a scale of factors of ten."""

import math

from _c1_04 import NUCLEIC, PROTEIN, SMALL, WATER, counts, log_axis

from bhb.figlib import WIDE, figure, tint

CODE = "C1"

# The kind (colour) and a name for each counted component. The one key part, the protein, is in the accent.
ROWS = [("water", WATER, "water", False), ("potassium ion", SMALL, "potassium", False),
        ("glutamate", SMALL, "glutamate", False), ("protein", PROTEIN, "protein", True),
        ("ribosome", NUCLEIC, "ribosome", False), ("messenger RNA", NUCLEIC, "messenger RNA", False),
        ("DNA", NUCLEIC, "DNA", False)]
RIBO_LO, RIBO_HI = 8.0e3, 7.2e4     # the ribosome count runs from slow to fast growth [@bremer1996]


def power_label(n):
    e = int(round(math.log10(n)))
    m = n / 10**e
    return rf"10^{{{e}}}" if abs(m - 1) < 0.05 else rf"{m:g}\times10^{{{e}}}"


@figure("c1-04-census", size=(WIDE, 2.9), aspect="auto",
        alt="A chart with a scale of counts that climbs by factors of ten, from one up to one hundred thousand "
            "million. Bars for one E. coli cell: water near twenty thousand million, potassium about a hundred "
            "million, glutamate a few tens of millions, protein about three million, ribosomes about eighteen "
            "thousand, messenger RNA a few thousand, and DNA a single loop marked as one. Each bar is coloured by its "
            "kind: small molecule, ion, protein, nucleic acid.")
def census(c):
    count = dict(counts())
    assert count["water"] == 2.0e10 and count["protein"] == 3.0e6 and count["DNA"] == 1     # from the data table
    x0, x1, hi = 0.0, 100.0, 11
    at = log_axis(c, x0, x1, 0.0, 0, hi, -2.4)
    gap, h = 2.9, 1.7
    for i, (comp, colour, name, key) in enumerate(ROWS):
        n = count[comp]
        y = (len(ROWS) - i) * gap
        tip = at(math.log10(n)) if n > 1 else x0
        c.text((x0 - 2, y + h / 2), name, pos="left", color="accent" if key else "ink")
        if n > 1:
            c.polygon([(x0, y), (tip, y), (tip, y + h), (x0, y + h)],
                      fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                      color="accent" if key else "ink", width=0.7)
            label_x = at(math.log10(RIBO_HI)) if comp == "ribosome" else tip     # clear the whisker
            c.label((label_x, y + h / 2), power_label(n), pos="right", color="accent" if key else "ink")
        else:
            c.circle((x0 + 1.3, y + h / 2), 1.1, color=colour, width=0.9)     # DNA: a single loop
            c.label((x0 + 2.8, y + h / 2), "1", pos="right", color="ink")
        if comp == "ribosome":      # the range from slow to fast growth, as a whisker on the bar tip
            lo, mid_hi = at(math.log10(RIBO_LO)), at(math.log10(RIBO_HI))
            c.segment((lo, y + h / 2), (mid_hi, y + h / 2), color="ink", width=0.8)
            for xw in (lo, mid_hi):
                c.segment((xw, y + h / 2 - 0.5), (xw, y + h / 2 + 0.5), color="ink", width=0.8)
    c.text((x1 / 2, -5.2), "number in one cell", pos="center", color="mutedtext")
