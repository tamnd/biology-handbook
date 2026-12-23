"""F3, Chapter 9, fig:one-step-two-step. An elimination in one step or in two."""

from _f3_09 import CODE, double_bond, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels. The top panel, one step: a base, a hydrogen on one carbon and a leaving group X on the next,"
       " with three curved arrows drawn together; an arrow leads to the alkene with the base-hydrogen bond made and X"
       " minus gone, labelled one pass, nothing stops here. The bottom panel, two steps: first the"
       " carbon-to-leaving-group bond breaks on its own to give a flat carbon with a plus charge, labelled"
       " carbocation; then a base takes a hydrogen from the neighbouring carbon and the freed pair becomes the double"
       " bond. A caption reads the one-step path has no intermediate; the two-step path stops once at a carbocation.")


@figure("f3-09-one-step-two-step", size=(w(1), 3.2), aspect="auto", alt=ALT)
def one_step_two_step(c):
    c.path([(0.4, 1.6), (11.6, 1.6)], color="light", width=0.8)
    c.text((0.5, 2.9), "one step", pos="left", size="footnotesize", color="ink")
    c.text((0.5, 1.4), "two steps", pos="left", size="footnotesize", color="ink")

    # top: one step
    y = 2.3
    c.label((1.6, y), r"\mathrm{H\!-\!C\!-\!C\!-\!X}", pos="center", size="small", color="ink")
    c.label((0.75, y + 0.35), r"\mathrm{B}", pos="center", size="footnotesize", color="accent")
    push(c, (0.9, y + 0.3), (1.1, y + 0.2), (1.25, y + 0.1), color="accent", width=0.7)
    c.arrow((2.7, y), (3.5, y), color="ink", width=0.9)
    c.label((4.0, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    double_bond(c, (4.15, y), (4.6, y), color="accent", width=0.9)
    c.label((4.75, y), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.text((6.1, y), "one pass, nothing stops here", pos="center", size="footnotesize", color="mutedtext")

    # bottom: two steps
    yb = 0.8
    c.label((1.4, yb), r"\mathrm{C\!-\!C\!-\!X}", pos="center", size="small", color="ink")
    push(c, (1.75, yb + 0.08), (1.95, yb + 0.4), (2.1, yb + 0.15), color="accent", width=0.7)
    c.arrow((2.5, yb), (3.3, yb), color="ink", width=0.9)
    c.label((3.8, yb), r"\mathrm{C^+}", pos="center", size="small", color="accent")
    c.text((3.8, yb - 0.4), "carbocation", pos="center", size="footnotesize", color="accent")
    c.arrow((4.4, yb), (5.2, yb), color="ink", width=0.9)
    c.label((5.6, yb), r"\mathrm{B}", pos="center", size="footnotesize", color="accent")
    c.label((6.5, yb), r"\mathrm{C}", pos="center", size="small", color="accent")
    double_bond(c, (6.65, yb), (7.1, yb), color="accent", width=0.9)
    c.label((7.25, yb), r"\mathrm{C}", pos="center", size="small", color="accent")

    # caption
    c.text((9.3, 1.7), "the one-step path has no intermediate;", pos="center", size="footnotesize", color="ink")
    c.text((9.3, 0.8), "the two-step path stops once at a carbocation", pos="center", size="footnotesize",
           color="mutedtext")
