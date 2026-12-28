"""G1, Chapter 3, fig:summary. The chapter in two panels: a count is never exact, so turn the gap into a number and
compare it with the critical value for its degrees of freedom.
"""

from _g1_03 import CODE, bar, chisq_pdf, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-03-summary", size=(w(0.95), 3.0), aspect="auto",
        alt="Two panels on the one idea of this chapter. The left panel, headed a count is never exact, shows a"
            " short bar for a counted class sitting a little above a dashed line marked expected, with a"
            " two-headed arrow between them labelled chance jitter. The right panel, headed turn the gap into a"
            " number, shows the chi-square formula sum of O minus E squared over E feeding an arrow into a"
            " chi-square curve; a vertical line cuts the tail at the critical value, with the word fit on its"
            " left and the word reject on its right. A line of text below both panels reads: a count fits a"
            " ratio when its chi-square stays below the critical value.")
def summary(c):
    c.segment((5.4, 0.6), (5.4, 6.6), color="light", width=0.8)

    # left panel: a count is never exact
    c.text((2.3, 6.3), "a count is never exact", pos="center", size="footnotesize")
    bar(c, 1.7, 1.2, 4.5, 1.1, fill=tint("accent", 0.5), edge="ink")
    yexp = 3.5
    c.segment((0.8, yexp), (2.9, yexp), color="ink", width=1.0, dash="dashed")
    c.text((3.0, yexp), "expected", pos="right", size="footnotesize", color="mutedtext")
    c.text((1.7, 4.5), "observed", pos="above", size="footnotesize")
    c.segment((2.25, 4.5), (2.8, 4.5), color="muted", width=0.7)
    c.arrow((2.6, 3.53), (2.6, 4.47), color="ink", width=0.9, both=True)
    c.text((2.75, 4.05), "chance jitter", pos="right", size="footnotesize", color="mutedtext")
    c.segment((0.6, 1.2), (3.6, 1.2), color="ink", width=1.0)

    # right panel: turn the gap into a number
    c.text((8.3, 6.3), "turn the gap into a number", pos="center", size="footnotesize")
    c.text((7.0, 5.4), r"\chi^{2} = \sum \frac{(O-E)^{2}}{E}", pos="center", size="footnotesize", math=True)
    c.arrow((7.0, 4.9), (7.0, 4.4), color="muted", width=0.9)
    # small chi-square curve
    xs = [0.1 + 0.08 * i for i in range(175)]
    def X(x):
        return 6.0 + 0.3 * x
    def Y(d):
        return 1.3 + 9.0 * d
    pts = [(X(x), Y(chisq_pdf(x, 3))) for x in xs if X(x) <= 10.2]
    c.spline(pts, color="ink", width=1.1)
    c.segment((6.0, 1.3), (10.4, 1.3), color="ink", width=1.0)
    crit = 7.81
    c.segment((X(crit), 1.3), (X(crit), 3.2), color="accent", width=1.0, dash="dashed")
    c.text((X(crit), 3.2), "critical value", pos="above", size="footnotesize", color="accent")
    c.text((X(3.0), 1.75), "fit", pos="center", size="footnotesize")
    c.text((X(crit) + 0.3, 2.6), "reject", pos="right", size="footnotesize")

    c.text((5.4, 0.2), "a count fits a ratio when its chi-square stays below the critical value", pos="center",
           size="footnotesize")
