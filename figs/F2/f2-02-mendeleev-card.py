"""F2, Chapter 2, fig:mendeleev-card. Mendeleev's 1869 prediction for the gap below aluminium beside the gallium
that filled it in 1875. Each predicted value is joined to the matching found value. Values from mendeleev1869 and
lecoq1875.
"""

from _f2_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

# (predicted line, found line) for each row, as plain words; the numbers match the text of the chapter.
ROWS = [
    ("mass about 68", "mass 69.7"),
    ("density about 5.9", "density 5.9"),
    ("low melting point", "melts at 30 degrees"),
    ("oxide E2O3", "oxide Ga2O3"),
]


def card(c, x0, y0, wdt, hgt, head, sub, lines, color):
    c.rounded_rect(x0, y0 - hgt, x0 + wdt, y0, 0.12, color=color, width=1.0)
    c.text((x0 + wdt / 2, y0 - 0.3), head, pos="center", size="footnotesize", color=color, math=False)
    c.text((x0 + wdt / 2, y0 - 0.62), sub, pos="center", size="footnotesize", math=False)
    ys = []
    for i, line in enumerate(lines):
        y = y0 - 1.0 - i * 0.42
        c.text((x0 + 0.18, y), line, pos="right", size="footnotesize", math=False)
        ys.append(y)
    return ys


@figure("f2-02-mendeleev-card", size=(w(0.85), 2.9), aspect="auto",
        alt="Two cards side by side. The left card, headed Predicted 1869, eka-aluminium, lists mass about 68,"
            " density about 5.9 times water, a low melting point, and an oxide of the form E two O three. The right"
            " card, headed Found 1875, gallium, lists mass 69.7, density 5.9 times water, melting point 30 degrees,"
            " and the oxide Ga two O three. Lines join each predicted value to the matching found value.")
def mendeleev_card(c):
    left = card(c, 0.0, 3.0, 2.5, 2.9, "Predicted 1869", "eka-aluminium",
                [r[0] for r in ROWS], "muted")
    right = card(c, 4.3, 3.0, 2.5, 2.9, "Found 1875", "gallium",
                 [r[1] for r in ROWS], "accent")
    for yl, yr in zip(left, right):
        c.segment((2.5, yl), (4.3, yr), color="light", width=0.6)
