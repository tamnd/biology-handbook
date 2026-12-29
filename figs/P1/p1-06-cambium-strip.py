"""P1, Chapter 6, fig:p1-06-cambium-strip (section 4). One cambium cell and its daughters, in four rows."""

from _p1_06 import BAST, PHLOEM, WOOD, XYLEM, hatch_band, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.2
ROWS = ["W W C B B", "W W W1 C B B", "W W W1 C B1 B B", "W W W1 W2 W3 W4 C B2 B1 B B"]
CW, CB, CC, RH = 0.42, 0.38, 0.20, 0.44
X0 = 0.42
YS = (2.52, 1.86, 1.20, 0.54)


@figure("p1-06-cambium-strip", size=(W, H), aspect="equal",
        alt="Four rows of cells, from the wood at the left to the bark at the right. The cambium cell is hatched. Panel 1: two wood cells W, the cambium cell, two bark cells B. Panel 2: a new wood cell W1 lies between the old wood and the "
            "cambium cell, one place further right. Panel 3: a new bark cell B1 lies between the cambium cell and the old bark. Panel 4: wood cells W1 to W4 and bark cells B1 and B2 are new; the cambium cell lies four places further right "
            "than in panel 1.")
def strip(c):
    c.view(0, W, 0, H)
    first = X0 + 2 * CW + CC / 2
    c.segment((first, 0.16), (first, 2.94), color="ink", width=0.9, dash="dashed")
    for k, (row, y) in enumerate(zip(ROWS, YS, strict=True)):
        c.text((0.14, y), rf"\strut\textbf{{{k + 1}}}")
        x = X0
        for name in row.split():
            d = {"W": CW, "B": CB, "C": CC}[name[0]]
            new = len(name) > 1
            fill = "white" if name == "C" else (XYLEM if new else WOOD) if name[0] == "W" else (PHLOEM if new else BAST)
            c.rounded_rect(x, y - RH / 2, x + d, y + RH / 2, 0.025, fill=fill, color="ink", width=1.5 if name[0] == "W" else 0.8)
            if name == "C":
                hatch_band(c, x + 0.015, x + d - 0.015, y - RH / 2 + 0.015, y + RH / 2 - 0.015, step=0.055)
                mid = x + d / 2
            else:
                say(c, x + d / 2, y, name)
            x += d
    c.arrow((first, 0.20), (mid, 0.20), color="ink", width=1.4)
    c.segment((mid, 0.14), (mid, YS[3] - RH / 2 - 0.02), color="ink", width=0.6)
    y = 3.04
    say(c, X0 + 0.26, y, "wood")
    say(c, first, y, "cambium")
    say(c, first + 0.68, y, "bark")
