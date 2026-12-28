"""F4, Chapter 15, fig:two-errors. The two curves behind a test. The left bell is the world of no effect, the right
bell the world of a real effect of a stated size. A vertical line marks the significance cut. The right tail of the
no-effect bell beyond the line is the false-alarm rate alpha; the part of the real-effect bell left of the line is
the missed-effect rate beta; the part to its right is the power, one minus beta.
"""

from _f4_15 import CODE, normal_pdf, w  # noqa: F401
from bhb.figlib import figure

NULL = normal_pdf(0.0, 1.0)
ALT = normal_pdf(3.2, 1.0)
XLO, XHI, YHI = -3.2, 6.4, 0.52
CRIT = 1.9

ALT_TEXT = ("Two overlapping bell curves on a horizontal scale of the test result, with no numbers on the axis. The"
            " left bell is centred at the left, labelled no effect; the right bell is centred to its right, labelled a"
            " real effect. A vertical line, labelled the line you draw, stands between them, a little into the right"
            " bell. The small right tail of the left bell beyond the line is shaded and labelled alpha, a false alarm."
            " The part of the right bell to the left of the line is shaded grey and labelled beta, a missed effect."
            " The larger part of the right bell to the right of the line is shaded and labelled power, one minus beta."
            " A note reads move the line right and alpha shrinks but beta grows.")


def area(f, x0, x1, n=60):
    pts = [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return pts + [(x1, 0.0), (x0, 0.0)]


@figure("f4-15-two-errors", size=(w(0.92), 3.2), aspect="auto", alt=ALT_TEXT)
def two_errors(c):
    c.axes(XLO, XHI, 0, YHI, xlabel="", ylabel="", xticks=(), yticks=(), origin=(XLO, 0))

    # power: the right-effect bell beyond the line
    c.region(area(ALT, CRIT, XHI), color="accent", k=0.82)
    # beta: the right-effect bell left of the line
    c.region(area(ALT, XLO, CRIT), color="ink", k=0.86)
    # alpha: the no-effect bell beyond the line
    c.region(area(NULL, CRIT, XHI), color="accent", k=0.5)

    c.function(NULL, XLO, XHI, n=240, color="mutedtext", width=1.2)
    c.function(ALT, XLO, XHI, n=240, color="accent", width=1.3)

    c.segment((CRIT, 0.0), (CRIT, YHI - 0.04), color="ink", width=1.2)
    c.text((CRIT, YHI - 0.02), "the line you draw", pos="above", size="scriptsize")

    c.text((0.0, NULL(0.0) + 0.02), "no effect", pos="above", size="scriptsize", color="mutedtext")
    c.text((3.2, ALT(3.2) + 0.02), "a real effect", pos="above", size="scriptsize", color="accent")

    # the alpha label stands clear of the bell on the right, and its arrow points into the small tail
    c.path([(4.55, 0.29), (CRIT + 0.3, 0.03)], color="accent", width=0.8, arrow="->")
    c.label((4.6, 0.31), r"\alpha", pos="right", size="scriptsize", color="accent")
    c.text((4.95, 0.31), "false alarm", pos="right", size="scriptsize", color="accent")

    c.text((-0.1, 0.16), r"$\beta$ missed", pos="center", size="scriptsize", color="mutedtext")
    c.path([(0.55, 0.13), (CRIT - 0.35, 0.03)], color="mutedtext", width=0.8, arrow="->")
    c.text((3.95, 0.11), "power", pos="center", size="scriptsize", color="accent")
    c.label((3.95, 0.045), r"1 - \beta", pos="center", size="scriptsize", color="accent")

    c.text((1.6, -0.06), "move the line right and $\\alpha$ shrinks but $\\beta$ grows",
           pos="below", size="scriptsize", color="mutedtext")
