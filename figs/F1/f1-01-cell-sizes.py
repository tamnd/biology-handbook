"""F1, Chapter 1, fig:cell-sizes. The size of a cell is a range, not a point, and it depends on the kind of cell and

on how it grows. Each bar runs from a low to a high value on a logarithmic length axis. The smallest free cells are a
fraction of a micrometre; the largest reach centimetres. Escherichia coli grown fast is larger than the same cells
grown slowly [schaechter1958]. Sizes from Cell Biology by the Numbers [milo2015]; the giant bacterium from [volland2022].
"""

from _f1_01 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 0.1, 2e4              # 0.1 micrometre to 2 centimetres, in micrometres
X0, X1 = 30, 95
DECADES = [(0.1, "0.1 µm"), (1.0, "1 µm"), (10.0, "10 µm"), (100.0, "0.1 mm"), (1000.0, "1 mm"), (10000.0, "1 cm")]
# (label, low, high) in micrometres, from small to large
BARS = [("a mycoplasma", 0.2, 0.3), ("E. coli, slow then fast", 1.0, 4.0), ("baker's yeast", 3.0, 6.0),
        ("a red blood cell", 7.0, 8.0), ("a human liver cell", 20.0, 30.0), ("a frog egg", 1000.0, 1300.0),
        ("Thiomargarita", 5000.0, 20000.0)]


@figure("f1-01-cell-sizes", size=(w(1), 2.9), aspect="auto",
        alt="A chart with a logarithmic length axis from 0.1 micrometre to 1 centimetre, marked at each power of ten."
            " Seven horizontal bars, each a cell drawn as a range from its low to its high size. A mycoplasma near 0.2"
            " to 0.3 micrometres. Escherichia coli from 1 to 4 micrometres, with a note that the cell is larger when"
            " it grows fast. Baker's yeast 3 to 6 micrometres. A red blood cell 7 to 8 micrometres. A human liver cell"
            " 20 to 30 micrometres. A frog egg about 1 millimetre. The bacterium Thiomargarita from about 5 to 20"
            " millimetres. The bars span five powers of ten, which shows a cell has no single size.")
def cell_sizes(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    ytop, ystep = 90, 11.5
    # the axis along the bottom
    ybase = ytop - ystep * len(BARS) - 2
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in DECADES:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")

    for i, (name, lo, hi) in enumerate(BARS):
        y = ytop - i * ystep
        xa, xb = X(lo), X(hi)
        c.rounded_rect(xa, y - 2.0, max(xb, xa + 0.6), y + 2.0, 1.2, color="ink", width=1.0, fill="white")
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
