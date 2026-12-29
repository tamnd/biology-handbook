"""F7, Chapter 16, fig:f7-16-melk-mice. The grafted-tumour test of the MELK paper, redrawn: a tumour grew in about the same share of injections whether the gene was there or cut.

The counts (24 of 34 and 23 of 34) are from the paper; each dot is one injection, filled where a tumour grew.

Redrawn from Giuliano and co-workers 2018 (eLife 7:e32838), figure 2, under CC BY 4.0."""

from _f7_16 import CODE, head, inch, say  # noqa: F401
from bhb.figlib import figure

GROUPS = [
    ("control", "24 of 34 grew", 24),
    ("gene cut", "23 of 34 grew", 23),
]
TOTAL = 34
COLS = 6


@figure(
    "f7-16-melk-mice",
    size=(5.3, 2.4),
    alt=(
        "Two blocks of 34 small circles, one block for control grafts and one for grafts with the MELK gene cut. "
        "In each block a circle is filled where a tumour grew and open where none grew. The control block has 24 "
        "filled, the cut block 23 filled, so the two look about the same. Below each, a count: 24 of 34 control "
        "injections and 23 of 34 cut injections gave a tumour. Redrawn from Giuliano and co-workers 2018 under the "
        "Creative Commons Attribution licence."
    ))
def melk_mice(c):
    inch(c)
    say(c, 2.65, 2.22, "A tumour grew in about the same share with the gene or without it.")
    say(c, 2.65, 2.02, r"\textit{Redrawn from Giuliano and co-workers 2018, eLife, CC BY 4.0. Each dot is one injection.}", size="footnotesize")
    dx, top = 0.16, 1.70
    for i, (lab, frac, grew) in enumerate(GROUPS):
        x0 = 0.75 + i * 2.65
        for n in range(TOTAL):
            col = n % COLS
            row = n // COLS
            filled = n < grew
            c.circle((x0 + col * dx, top - row * dx), 0.045,
                     fill="series1" if filled else "white", color="series1", width=0.8)
        head(c, x0 + (COLS - 1) * dx / 2, 0.62, lab)
        say(c, x0 + (COLS - 1) * dx / 2, 0.38, frac, size="footnotesize")
