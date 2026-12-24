"""F1, Chapter 6, fig:concentration. The concentration of macromolecules in a laboratory tube and inside a cell, on a

logarithmic axis. The cell is about a hundred times more concentrated than a usual laboratory solution. Cell values
from Zimmerman and Trach [zimmerman1991].
"""

from _f1_06 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1.0, 1000.0           # grams per litre
X0, X1 = 26, 96
DECADES = [(1.0, "1"), (10.0, "10"), (100.0, "100"), (1000.0, "1000")]
BARS = [("a test tube", 1.0, 10.0, "white"), ("the inside of a cell", 100.0, 400.0, "ink")]


@figure("f1-06-concentration", size=(w(0.85), 2.0), aspect="auto",
        alt="A chart with a logarithmic axis of concentration in grams per litre, marked at 1, 10, 100 and 1000. Two"
            " horizontal bars. The upper bar, a laboratory test tube, runs from 1 to 10 grams per litre. The lower"
            " bar, the inside of a cell, runs from about 100 to 400 grams per litre and is drawn thick and dark. The"
            " gap between the two bars is about a hundredfold, which shows the inside of a cell is far more"
            " concentrated than the solutions a laboratory uses.")
def concentration(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    ytop, ystep = 60, 20
    ybase = ytop - ystep * len(BARS) - 6
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in DECADES:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")
    c.text(((X0 + X1) / 2, ybase - 9), "concentration (g/L)", pos="below", size="footnotesize", color="mutedtext")

    for i, (name, lo, hi, fill) in enumerate(BARS):
        y = ytop - i * ystep
        xa, xb = X(lo), X(hi)
        c.rounded_rect(xa, y - 3.2, xb, y + 3.2, 1.4, color="ink", width=1.1, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
