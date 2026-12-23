"""G1, Chapter 12, fig:duplication-bar. How a duplication behaves. Two copies of a stretch pair out of register and
cross over unequally, giving one chromosome a single copy (a round eye) and the other three copies (an even smaller
eye). In a duplication heterozygote the chromosome with the extra copy loops out when it pairs with a normal one.
"""

from _g1_12 import CODE, hbar, w  # noqa: F401
from bhb.figlib import figure, tint

HW = 0.12


def bar(c, x0, x1, y, shaded=(), colour="ink"):
    """A horizontal chromosome from x0 to x1. shaded is a list of (a, b) stretches drawn as a darker block."""
    for a, b in shaded:
        c.rounded_rect(a, y - HW + 0.01, b, y + HW - 0.01, 0.04, color=None, width=0, fill=tint("accent", 0.5))
    hbar(c, x0, x1, y, hw=HW, colour=colour, fill=None)


@figure("g1-12-duplication-bar", size=(w(1), 3.5), aspect="equal",
        alt="Two parts. The upper part shows two chromosomes pairing out of register: the top bar carries a shaded"
            " segment labelled the doubled stretch and the lower bar carries the same shaded segment, but they are"
            " offset so one copy on top lines up with the gap beside the copy below. A cross-over X mark sits between"
            " them. Arrows lead to two product chromosomes: one with a single copy of the segment, labelled one copy,"
            " round eye, and one with three copies in a row, labelled three copies, smaller eye. The lower part shows"
            " a normal X with one shaded segment beside a Bar X with the segment drawn twice; when they pair in"
            " meiosis the Bar X buckles out into a loop over its extra copy, labelled duplication loop.")
def duplication_bar(c):
    # --- upper part: unequal crossing over between two out-of-register chromosomes
    yt, yb = 6.5, 5.9
    bar(c, 0.4, 2.9, yt, shaded=[(1.3, 1.7), (1.9, 2.3)])
    bar(c, 0.6, 3.1, yb, shaded=[(1.5, 1.9), (2.1, 2.5)])
    c.text((1.9, yt + 0.28), "the doubled stretch", pos="above", size="footnotesize", color="accent")
    # the cross-over X between the misaligned copies
    c.segment((1.75, yt - HW), (1.95, yb + HW), color="ink", width=1.2)
    c.segment((1.95, yt - HW), (1.75, yb + HW), color="ink", width=1.2)
    # arrow to the two products
    c.arrow((3.3, 6.2), (4.3, 6.2), color="muted", width=1.0)
    bar(c, 4.6, 6.7, 6.6, shaded=[(5.4, 5.8)])
    c.text((7.0, 6.6), "one copy: round eye", pos="right", size="footnotesize")
    bar(c, 4.6, 7.0, 5.9, shaded=[(5.3, 5.7), (5.8, 6.2), (6.3, 6.7)])
    c.text((7.3, 5.9), "three copies: smaller eye", pos="right", size="footnotesize")

    # --- lower part: a duplication heterozygote pairing in meiosis
    ny, by2 = 2.3, 1.7
    bar(c, 0.4, 2.9, ny, shaded=[(1.5, 1.9)])
    c.text((3.1, ny), "normal X, one copy", pos="right", size="footnotesize", color="mutedtext")
    bar(c, 0.4, 2.9, by2, shaded=[(1.3, 1.7), (1.75, 2.15)])
    c.text((3.1, by2), "Bar X, two copies", pos="right", size="footnotesize", color="mutedtext")
    # the duplication loop: the Bar X bulges below over its extra copy
    c.spline([(1.3, by2 - HW), (1.25, by2 - 0.5), (1.75, by2 - 0.62), (2.2, by2 - 0.5),
              (2.15, by2 - HW)], color="ink", width=1.0)
    c.text((1.75, by2 - 0.78), "duplication loop", pos="below", size="footnotesize")
