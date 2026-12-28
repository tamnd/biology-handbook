"""F3, Chapter 4, fig:f3-04-glucose-chair. The chair of beta-D-glucose with every large group equatorial."""

from _f3_kit import CODE, glucopyranose, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-glucose-chair",
    size=(5.02, 2.4),
    alt="The chair of beta-D-glucose. A six-membered ring in the chair shape, with the ring oxygen marked O"
    " at the back right. Four large groups are drawn in the accent colour on equatorial bonds, pointing"
    " outward around the rim: three hydroxyl groups marked HO, and at the back the bond to the sixth"
    " carbon, which ends in OH. The hydroxyl group of carbon 1, at the right, is equatorial too and drawn"
    " in black, with the note that it can point either way. The small hydrogen atoms sit on the axial"
    " bonds. A note reads every large group is equatorial, so none crowds another.")
def glucose_chair(c):
    inch(c)
    m = glucopyranose(c, (2.4, 0), b=0.55, width=1.2, hi="O2 C2-O2 O3 C3-O3 O4 C4-O4 C6 C5-C6 O6 C6-O6")
    m.number("C1", "$1$", -60, 0.13, color="muted")
    lines(c, (3.55, 0.08), "carbon 1, its group|can point either way", pos="right", align="left", color="muted")
    lines(c, (2.75, -0.95), "every large group is equatorial,|so none crowds another", pos="below", gap=0)
