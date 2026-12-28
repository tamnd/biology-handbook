"""F3, Chapter 16, fig:f3-16-isotope-pattern. The lines beside the molecular ion for carbon and for one chlorine atom."""

from _f3_16 import scale
from _f3_kit import CODE, inch, lines, spot  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-isotope-pattern", size=(4.86, 2.3),
        alt="Two small mass spectra side by side, each showing only the top end near the molecular ion. On the"
            " left, labelled carbon, a tall line at M and a very short line one unit to the right at M plus 1,"
            " with a note the M plus 1 line is about 1.1 percent for each carbon. On the right, labelled one"
            " chlorine, a tall line at M and a line two units to the right at M plus 2 about one third as tall,"
            " with a note chlorine gives M and M plus 2 near 3 to 1. A caption reads the isotopes count carbons"
            " and spot a chlorine or a bromine.")
def isotope_pattern(c):
    inch(c)
    for x, title, rows, words in ((0.0, "carbon", ((0, 100), (1, 6.6)), "M + 1 is about 1.1 per cent|of M for each carbon"),
                                  (2.6, "one chlorine", ((0, 100), (2, 32)), "M and M + 2 stand|near 3 to 1")):
        scale(x + 0.35, x + 1.65, -0.5, 2.5)
        c.segment((x + 0.13, 0), (x + 1.87, 0), width=0.9)
        for v, s in ((0, "M"), (1, "M + 1"), (2, "M + 2")):
            xx = x + 0.4 + 0.6 * v
            c.segment((xx, 0), (xx, -0.045), width=0.8)
            c.text((xx, -0.07), s, pos="below", gap=0)
        for v, h in rows:
            xx = x + 0.4 + 0.6 * v
            c.segment((xx, 0), (xx, 1.2 * h / 100), width=3.0, color="accent" if v else "ink")
        c.text((x + 1.0, 1.35), title, pos="center")
        lines(c, (x + 1.0, -0.36), words, pos="below", gap=0, color="accent")
    c.text((2.3, -0.9), "the isotopes count carbons and spot a chlorine or a bromine", pos="center", color="muted")
