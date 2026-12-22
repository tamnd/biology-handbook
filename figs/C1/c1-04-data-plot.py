"""C1, Chapter 4, fig:data-plot. One table, two pictures: the dry-mass bar and the census, both from ecoli-contents."""

import math

from _c1_04 import (
    LIPID,
    NUCLEIC,
    PROTEIN,
    SMALL,
    STORE,
    WATER,
    counts,
    dry_mass_shares,
    log_axis,
)

from bhb.figlib import figure, tint

CODE = "C1"

KIND = {"protein": PROTEIN, "RNA": NUCLEIC, "DNA": NUCLEIC, "lipid": LIPID, "lipopolysaccharide": LIPID,
        "cell wall (murein)": LIPID, "glycogen": STORE, "other small molecules and ions": SMALL}
# The counted kinds for the small census, in the order they are drawn, with the colour of each.
CENSUS = [("water", WATER), ("potassium ion", SMALL), ("glutamate", SMALL), ("protein", PROTEIN),
          ("ribosome", NUCLEIC), ("messenger RNA", NUCLEIC), ("DNA", NUCLEIC)]


@figure("c1-04-data-plot", size=(4.7, 2.6), panels=2, aspect="auto",
        alt="Two small charts from one data table. Left, by mass: a horizontal bar of the dry mass with protein the "
            "largest part and the rest in smaller bands. Right, by count: bars on a scale that climbs by factors of "
            "ten, water and the ions the longest, protein shorter, DNA a single mark. Both are headed built from "
            "ecoli-contents.")
def data_plot(left, right):
    _mass_bar(left)
    _census(right)


def _mass_bar(c):
    shares = dry_mass_shares()
    high, x = 7.0, 0.0
    for name, pct in shares:
        colour = KIND[name]
        key = colour == PROTEIN
        c.polygon([(x, 0), (x + pct, 0), (x + pct, high), (x, high)],
                  fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                  color="accent" if key else "ink", width=0.6)
        x += pct
    assert abs(x - 100) <= 1
    c.text((50, high + 2.0), r"\text{built from ecoli-contents}", pos="center", color="mutedtext")
    c.text((50, -2.2), r"\text{by mass}", pos="center", color="ink")


def _census(c):
    count = dict(counts())
    assert count["water"] == 2.0e10 and count["protein"] == 3.0e6 and count["DNA"] == 1
    x0, x1, hi = 0.0, 100.0, 11
    at = log_axis(c, x0, x1, 0.0, 0, hi, -2.2)
    gap, h = 2.6, 1.5
    for i, (comp, colour) in enumerate(CENSUS):
        n = count[comp]
        y = (len(CENSUS) - i) * gap
        if n > 1:
            tip = at(math.log10(n))
            key = comp == "protein"
            c.polygon([(x0, y), (tip, y), (tip, y + h), (x0, y + h)],
                      fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                      color="accent" if key else "ink", width=0.6)
        else:
            c.circle((x0 + 1.3, y + h / 2), 1.0, color=colour, width=0.8)     # DNA: a single loop
    top = len(CENSUS) * gap + h + 1.6
    c.text((x1 / 2, top), r"\text{built from ecoli-contents}", pos="center", color="mutedtext")
    c.text((x1 / 2, -5.0), r"\text{by count}", pos="center", color="ink")
