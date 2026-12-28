"""G1, Chapter 3, fig:chisq-curves. The spread of the chi-square number when the ratio is true, for one and three
degrees of freedom, with the 5 percent critical values 3.84 and 7.81 cutting the right tails.
"""

from _g1_03 import CODE, chisq_pdf, w  # noqa: F401
from bhb.figlib import figure, tint


XMAX = 12.0
YSCALE = 4.2          # y units per unit density
XSCALE = 0.62         # x units per unit chi-square


def px(x):
    return 0.6 + x * XSCALE


def py(d):
    return d * YSCALE


@figure("g1-03-chisq-curves", size=(w(0.95), 3.0), aspect="auto",
        alt="Two chi-square curves on one pair of axes. The horizontal axis is the chi-square value from 0 to 12, the"
            " vertical axis is the chance density. The first curve, for one degree of freedom, is a solid line that is"
            " very high near zero and falls steeply, hugging the axis beyond about 4. The second curve, for three"
            " degrees of freedom, is a dashed line that rises from zero to a low hump near 1 and then falls slowly,"
            " still above the axis at 8. A vertical line at 3.84 cuts the one-degree curve, and the small area to its"
            " right is shaded: this is the upper 5 percent. A second vertical line at 7.81 cuts the three-degree curve,"
            " and the small area to its right is shaded likewise. Labels read 1 degree of freedom, 3 degrees of"
            " freedom, and 5 percent critical values 3.84 and 7.81.")
def chisq_curves(c):
    # axes
    c.segment((px(0), 0), (px(XMAX) + 0.3, 0), color="ink", width=1.0, arrow="->")
    c.segment((px(0), 0), (px(0), py(0.5) + 0.3), color="ink", width=1.0, arrow="->")
    c.text((px(6), -0.16), "chi-square", pos="below", size="footnotesize", color="mutedtext")
    c.text((px(0), py(0.5) + 0.3), "density", pos="above", size="footnotesize", color="mutedtext")
    for x in (0, 2, 4, 6, 8, 10, 12):
        c.tick((px(x), 0), (0, 1))
        c.text((px(x), 0), str(x), pos="below", size="footnotesize", color="mutedtext", math=False)

    # df = 1 curve (solid), from the top of the axis
    xs1 = [0.43 + 0.04 * i for i in range(int((XMAX - 0.43) / 0.04) + 1)]   # 0.5 at x = 0.43
    pts1 = [(px(x), min(py(chisq_pdf(x, 1)), py(0.5))) for x in xs1]
    c.spline(pts1, color="ink", width=1.2)

    # df = 3 curve (dashed)
    xs3 = [0.02 + 0.06 * i for i in range(int((XMAX - 0.02) / 0.06) + 1)]
    pts3 = [(px(x), py(chisq_pdf(x, 3))) for x in xs3]
    c.spline(pts3, color="ink", width=1.2, dash="dashed")

    # critical line and shaded right tail for df = 1
    crit1 = 3.84
    c.segment((px(crit1), 0), (px(crit1), py(0.28)), color="accent", width=1.0, dash="dashed")
    tail1 = [(px(crit1), 0)] + [(px(x), py(chisq_pdf(x, 1))) for x in xs1 if x >= crit1] + [(px(XMAX), 0)]
    c.region(tail1, color="accent", edge=None)

    # critical line and shaded right tail for df = 3
    crit3 = 7.81
    c.segment((px(crit3), 0), (px(crit3), py(0.28)), color="accent", width=1.0, dash="dashed")
    tail3 = [(px(crit3), 0)] + [(px(x), py(chisq_pdf(x, 3))) for x in xs3 if x >= crit3] + [(px(XMAX), 0)]
    c.region(tail3, color="accent", edge=None)

    # labels
    c.text((px(0.85), py(0.42)), "1 degree of freedom", pos="right", size="footnotesize")
    c.text((px(4.2), py(0.17)), "3 degrees of freedom", pos="right", size="footnotesize")
    c.text((px(crit1), py(0.3)), "3.84", pos="above", size="footnotesize", color="accent", math=False)
    c.text((px(crit3), py(0.3)), "7.81", pos="above", size="footnotesize", color="accent", math=False)
    c.text((px(8.5), py(0.42)), "shaded tail: upper 5 percent", pos="right", size="footnotesize",
           color="mutedtext")
