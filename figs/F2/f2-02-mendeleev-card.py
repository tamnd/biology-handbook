"""F2, Chapter 2, fig:mendeleev-card. Mendeleev's 1869 prediction for the gap below aluminium beside the gallium
that filled it in 1875. Each predicted value is joined to the matching found value. Values from mendeleev1869 and
lecoq1875.
"""

from _f2_02 import w
from bhb.figlib import figure

# (predicted line, found line) for each row; the numbers match the text of the chapter.
ROWS = [
    ("mass about 68", "mass 69.7"),
    ("density about 5.9", "density 5.9"),
    ("low melting point", "melts at 30 degrees"),
    (r"oxide $\mathrm{E_2O_3}$", r"oxide $\mathrm{Ga_2O_3}$"),
]


def card(c, x0, wide, head, sub, rows, color):
    c.rounded_rect(x0, 0, x0 + wide, 1.95, 0.08, color=color, width=1.0)
    c.text((x0 + wide / 2, 1.78), head, color=color)
    c.text((x0 + wide / 2, 1.55), sub)
    for i, row in enumerate(rows):
        c.text((x0 + 0.1, 1.2 - i * 0.32), row, pos="right")


@figure("f2-02-mendeleev-card", size=(w(0.85), 2.1),
        alt="Two cards side by side. The left card, headed Predicted 1869, eka-aluminium, lists atomic mass about 68,"
            " density about 5.9 times water, a low melting point, and an oxide of the form E two O three. The right"
            " card, headed Found 1875, gallium, lists atomic mass 69.7, density 5.9 times water, melting point 30"
            " degrees, and the oxide Ga two O three. Lines join each predicted value to the matching found value.")
def mendeleev_card(c):
    card(c, 0.0, 1.95, "Predicted 1869", "eka-aluminium", [r[0] for r in ROWS], "muted")
    card(c, 2.45, 1.95, "Found 1875", "gallium", [r[1] for r in ROWS], "accent")
    for i in range(4):
        c.segment((2.0, 1.2 - i * 0.32), (2.4, 1.2 - i * 0.32), color="muted", width=0.6, dash="dashed")
