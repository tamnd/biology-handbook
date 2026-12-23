"""F1, Chapter 2, fig:count-timeline. The count of cells in one body across the years: an old round guess, the sharp
2013 figure, and the 2016 range.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-count-timeline", size=(w(0.85), 2.4), aspect="auto",
        alt="A line of time with three stops. The first stop is an old round guess of about ten to the fourteen"
            " cells, drawn faint with a question mark. The second stop, 2013, is a sharp point at 3.72 times ten to"
            " the thirteen. The third stop, 2016, is about 3 times ten to the thirteen with a small bracket of"
            " uncertainty.")
def count_timeline(c):
    c.segment((-0.5, 0), (10.5, 0), color="ink", width=1.0, dash="solid")
    c.arrow((10.0, 0), (10.6, 0), color="ink", width=1.0)
    c.text((10.6, -0.3), "time", pos="below", size="footnotesize", color="muted")
    # the old guess
    c.point((2.0, 0), color="muted", hollow=True, r=2.6)
    c.text((2.0, -0.35), "old guess", pos="below", size="footnotesize", color="muted")
    c.text((2.0, 0.35), "$\\sim\\!10^{14}$ ?", pos="above", size="small", color="muted")
    # 2013
    c.point((6.0, 0), color="ink", r=2.6)
    c.text((6.0, -0.35), "2013", pos="below", size="footnotesize")
    c.text((6.0, 0.35), "$3.72\\times10^{13}$", pos="above", size="small")
    # 2016
    c.point((9.0, 0), color="accent", r=2.6)
    c.text((9.0, -0.35), "2016", pos="below", size="footnotesize", color="accent")
    c.segment((8.4, 1.0), (9.6, 1.0), color="accent", width=1.2)
    c.tick((8.4, 1.0), (0, 1), length=6, color="accent")
    c.tick((9.6, 1.0), (0, 1), length=6, color="accent")
    c.segment((9.0, 0), (9.0, 1.0), color="accent", width=0.6, dash="dashed")
    c.text((9.0, 1.05), "$\\sim\\!3\\times10^{13}$", pos="above", size="small", color="accent")
