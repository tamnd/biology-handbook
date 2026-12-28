"""G1, Chapter 12, fig:duplication-bar. How a duplication behaves. Two copies of a stretch pair out of register and
cross over unequally, giving one chromosome a single copy (a round eye) and the other three copies (an even smaller
eye). In a duplication heterozygote the chromosome with the extra copy loops out when it pairs with a normal one.
"""

from _g1_12 import CODE, block, hbar, looped, w  # noqa: F401
from bhb.figlib import figure, tint


HW = 0.13
ONE = tint("accent", 0.45)      # the two copies of the doubled stretch, in two shades
TWO = tint("accent", 0.7)


def bar(c, x0, x1, y, copies=()):
    """A horizontal chromosome from x0 to x1. copies is a list of (a, b, colour): the doubled stretch."""
    hbar(c, x0, x1, y, hw=HW, fill="white")
    for a, b, colour in copies:
        block(c, a, b, y, HW, colour)


@figure("g1-12-duplication-bar", size=(w(1), 3.5), aspect="equal",
        alt="Two parts. The upper part shows two chromosomes pairing out of register: each bar carries two"
            " shaded copies of one segment side by side, labelled the doubled stretch, but the lower bar is"
            " shifted by one copy, so the second copy on top lies over the first copy below. A cross-over X mark"
            " sits between them. Arrows lead to two product chromosomes: one with a single copy of the segment,"
            " labelled one copy, round eye, and one with three copies in a row, labelled three copies, smaller"
            " eye. The lower part shows a normal X with one shaded segment beside a Bar X with the segment drawn"
            " twice; when they pair in meiosis the Bar X buckles out into a loop over its extra copy, labelled"
            " duplication loop.")
def duplication_bar(c):
    # --- upper part: two chromosomes, each with two copies, pair one copy out of register and cross over
    yt, yb = 5.7, 5.05
    bar(c, 0.4, 3.0, yt, [(1.2, 1.7, ONE), (1.7, 2.2, TWO)])
    bar(c, 0.9, 3.5, yb, [(1.7, 2.2, ONE), (2.2, 2.7, TWO)])
    c.text((1.7, yt + 0.18), "the doubled stretch", pos="above", size="footnotesize", color="accent")
    c.segment((1.85, yt - HW), (2.05, yb + HW), color="ink", width=1.4)
    c.segment((2.05, yt - HW), (1.85, yb + HW), color="ink", width=1.4)
    # the two products
    c.arrow((3.75, 5.45), (4.65, 5.7), color="muted", width=1.0)
    c.arrow((3.75, 5.3), (4.65, 5.05), color="muted", width=1.0)
    bar(c, 4.9, 6.5, yt, [(5.45, 5.7, ONE), (5.7, 5.95, TWO)])
    c.text((7.75, yt), "one copy: round eye", pos="right", size="footnotesize")
    bar(c, 4.9, 7.5, yb, [(5.45, 5.95, ONE), (5.95, 6.2, TWO), (6.2, 6.45, ONE), (6.45, 6.95, TWO)])
    c.text((7.75, yb), "three copies: smaller eye", pos="right", size="footnotesize")
    c.segment((0.4, 4.45), (11.3, 4.45), color="light", width=0.8)

    # --- lower part: a duplication heterozygote pairing in meiosis
    ny, by = 3.9, 3.45
    bar(c, 2.0, 5.0, ny, [(2.95, 3.45, ONE)])
    c.text((5.3, ny), "normal X, one copy", pos="right", size="footnotesize", color="mutedtext")
    looped(c, 2.0 + HW, 3.5, 3.78, 5.0 - HW, by, HW, up=-1, r=0.36, loop=TWO)
    block(c, 2.95, 3.37, by, HW, ONE)
    c.text((5.3, by), "Bar X, two copies", pos="right", size="footnotesize", color="mutedtext")
    c.text((4.25, by - 0.55), "duplication loop", pos="right", size="footnotesize")
