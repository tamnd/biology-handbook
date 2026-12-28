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


@figure("c1-04-data-plot", size=(4.7, 2.5), panels=2, alt="Two small charts from one data table. Left, by mass: a horizontal bar of the dry mass with protein the "
            "largest part and the rest in smaller bands. Right, by count: bars on a scale that climbs by factors of "
            "ten, water and the ions the longest, protein shorter, DNA a single mark. Both are headed built from "
            "ecoli-contents.")
def data_plot(left, right):
    left.view(0, 2.2, 0, 2.05)
    right.view(0, 2.2, 0, 2.05)
    _mass_bar(left)
    _census(right)


def _mass_bar(c):
    shares = dry_mass_shares()
    x, s = 0.05, 0.021
    for name, pct in shares:
        colour = KIND[name]
        key = colour == PROTEIN
        c.polygon([(x, 0.55), (x + pct * s, 0.55), (x + pct * s, 1.75), (x, 1.75)],
                  fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                  color="accent" if key else "ink", width=0.6)
        x += pct * s
    assert abs(x - 0.05 - 100 * s) <= s
    c.text((1.1, 1.8), r"\text{built from ecoli-contents}", pos="above", color="mutedtext")
    c.text((1.1, 0.0), r"\text{by mass}", pos="above", color="ink")


def _census(c):
    count = dict(counts())
    assert count["water"] == 2.0e10 and count["protein"] == 3.0e6 and count["DNA"] == 1
    x0 = 0.1
    at = log_axis(c, x0, 2.0, 0.45, 0, 11, 0.05, every=2)
    gap, h = 0.18, 0.12
    for i, (comp, colour) in enumerate(CENSUS):
        n = count[comp]
        y = 0.55 + (len(CENSUS) - 1 - i) * gap
        if n > 1:
            tip = at(math.log10(n))
            key = comp == "protein"
            c.polygon([(x0, y), (tip, y), (tip, y + h), (x0, y + h)],
                      fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                      color="accent" if key else "ink", width=0.6)
        else:
            c.circle((x0 + 0.07, y + h / 2), 0.055, color=colour, width=0.8)     # DNA: a single loop
    c.text((1.1, 1.8), r"\text{built from ecoli-contents}", pos="above", color="mutedtext")
    c.text((1.1, 0.0), r"\text{by count}", pos="above", color="ink")
