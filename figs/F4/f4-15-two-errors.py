"""F4, Chapter 15, fig:two-errors. The two curves behind a test. The left bell is the world of no effect, the right
bell the world of a real effect of a stated size. A vertical line marks the significance cut. The right tail of the
no-effect bell beyond the line is the false-alarm rate alpha; the part of the real-effect bell left of the line is
the missed-effect rate beta; the part to its right is the power, one minus beta. The scale is in standard errors: the
line leaves five in a hundred of the left bell beyond it, and the right bell stands where the power is 0.80.
"""

from _f4_15 import CODE, Phi, normal_pdf, w  # noqa: F401
from _f4_page import area, page, plot
from bhb.figlib import figure

ALT = ("Two overlapping bell curves over one horizontal scale with no numbers, the gap between the two group means. The"
       " left curve is labelled no effect and the right curve is labelled a real effect. A vertical line, labelled the"
       " line you draw, stands between the two centres. The small right tail of the no-effect curve beyond the line is"
       " shaded and labelled alpha, false alarm. The part of the effect curve to the left of the line is shaded grey"
       " and labelled beta, missed. The larger part of the effect curve to the right of the line is shaded in the"
       " accent and labelled power, one minus beta. A note reads move the line right and alpha shrinks but beta"
       " grows.")

SIZE = (w(0.92), 2.95)
CRIT, EFFECT = 1.645, 1.645 + 0.842
LO, HI = -3.2, EFFECT + 3.2
NULL, REAL = normal_pdf(0.0, 1.0), normal_pdf(EFFECT, 1.0)


@figure("f4-15-two-errors", size=SIZE, alt=ALT)
def two_errors(c):
    wid, _ = page(c, *SIZE)
    f = plot(c, (LO, HI), (0, 0.4), (0.05, 0.55, wid - 0.18, 2.25), xlabel="gap between the two group means")
    assert round(1 - Phi(CRIT), 3) == 0.05 and round(Phi(EFFECT - CRIT), 3) == 0.8

    c.region(area(f, REAL, CRIT, HI), color="accent", k=0.82)     # the power
    c.region(area(f, REAL, LO, CRIT), color="ink", k=0.82)        # beta
    c.region(area(f, NULL, CRIT, HI), color="accent", k=0.45)     # alpha
    c.curve(f.fn(NULL, LO, HI, 200), color="muted", width=1.2)
    c.curve(f.fn(REAL, LO, HI, 200), width=1.3)

    c.segment(f(CRIT, 0), f(CRIT, 0.45), color="ink", width=1.2)
    c.text(f(CRIT, 0.485), "the line you draw")
    c.text(f(-0.3, 0.427), "no effect", color="muted")
    c.text(f(EFFECT + 0.5, 0.427), "a real effect", color="accent")

    c.text(f(-0.35, 0.14), r"$\beta$ missed")
    c.segment(f(0.25, 0.115), f(CRIT - 0.5, 0.05), width=0.7, arrow="->")
    c.text(f(2.65, 0.235), "power", color="accent")
    c.label(f(2.65, 0.19), r"1 - \beta", pos="center", size="footnotesize", color="accent")
    c.text(f(4.85, 0.21), r"$\alpha$ false alarm", color="accent")
    c.segment(f(4.2, 0.18), f(CRIT + 0.25, 0.03), color="accent", width=0.7, arrow="->")
    c.text((f(CRIT, 0)[0], 0.08), "move the line right and $\\alpha$ shrinks but $\\beta$ grows", color="muted")
