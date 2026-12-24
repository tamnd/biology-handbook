"""F3, Chapter 16, fig:isotope-pattern. The isotope lines beside the molecular ion: carbon-13 and chlorine."""

from _f3_16 import CODE, stick, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two small mass spectra side by side, each showing only the top end near the molecular ion. On the left,"
       " labelled carbon, a tall line at M and a very short line one unit to the right at M plus 1, with a note the M"
       " plus 1 line is about 1.1 percent for each carbon. On the right, labelled one chlorine, a tall line at M and"
       " a line two units to the right at M plus 2 about one third as tall, with a note chlorine gives M and M plus 2"
       " near 3 to 1. A caption reads the isotopes count carbons and spot a chlorine or a bromine.")


def panel(c, x0, title, lines, note):
    base = x0
    c.path([(base - 0.3, 0), (base + 3.0, 0)], color="ink", width=0.6)
    for dx, h, lab in lines:
        stick(c, base + dx, h, color="ink", width=1.4)
        c.label((base + dx, h), lab, pos="above", size="scriptsize", color="ink")
    c.text((base + 1.3, 4.6), title, pos="center", size="footnotesize", color="accent")
    c.text((base + 1.3, -0.5), note, pos="center", size="scriptsize", color="mutedtext")


@figure("f3-16-isotope-pattern", size=(w(0.92), 2.7), aspect="auto", alt=ALT)
def isotope_pattern(c):
    panel(c, 0.0, "carbon", [(0.0, 4.0, "M"), (0.9, 0.5, r"\mathrm{M}{+}1")],
          "M+1 near 1.1 per cent per carbon")
    panel(c, 5.0, "one chlorine", [(0.0, 4.0, "M"), (1.8, 1.4, r"\mathrm{M}{+}2")],
          "M and M+2 near 3 to 1")
    c.text((4.5, -1.3), "the isotopes count carbons and spot a chlorine or a bromine",
           pos="center", size="scriptsize", color="ink")
