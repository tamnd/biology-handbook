"""F3, Chapter 9, fig:reverse-pair. Elimination and addition on one energy graph."""

from _f3_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("One energy graph with the reaction progress on the horizontal axis and energy on the vertical axis. A single"
       " curve rises from a lower left well, labelled alkene plus water, to one peak in the middle, then falls to a"
       " lower right well, labelled alcohol. A right-pointing arrow along the top is labelled addition, uses the"
       " double bond; a left-pointing arrow along the top is labelled elimination, makes the double bond. The one"
       " peak is marked the same highest point for both directions. A note reads a reaction and its reverse share one"
       " path and one peak; only the direction differs.")


@figure("f3-09-reverse-pair", size=(w(0.95), 2.9), aspect="auto", alt=ALT)
def reverse_pair(c):
    x0, x1, y0, y1 = 0.9, 9.6, 0.8, 2.6
    c.path([(x0, y0), (x1 + 0.2, y0)], color="ink", width=0.9, arrow="->")
    c.path([(x0, y0), (x0, y1 + 0.3)], color="ink", width=0.9, arrow="->")
    c.text(((x0 + x1) / 2, y0 - 0.32), "progress", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 - 0.1, y1 + 0.2), "energy", pos="right", size="footnotesize", color="mutedtext")

    # the single curve with one peak
    c.spline([(1.6, 1.2), (3.2, 1.35), (5.25, 2.5), (7.3, 1.1), (8.9, 0.98)], color="accent", width=1.3)
    c.point((5.25, 2.5), color="ink", r=1.6)
    c.text((5.25, 2.72), "the same highest point", pos="center", size="footnotesize", color="mutedtext")

    # the wells
    c.text((2.0, 1.0), "alkene + water", pos="center", size="footnotesize", color="ink")
    c.text((8.3, 0.78), "alcohol", pos="center", size="footnotesize", color="ink")

    # the two directions, each along its slope
    c.arrow((2.9, 1.7), (4.3, 2.2), color="ink", width=0.8)
    c.text((2.7, 2.05), "addition", pos="center", size="footnotesize", color="ink")
    c.arrow((7.0, 1.7), (5.9, 2.2), color="mutedtext", width=0.8)
    c.text((7.6, 2.05), "elimination", pos="center", size="footnotesize", color="mutedtext")
