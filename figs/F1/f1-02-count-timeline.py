"""F1, Chapter 2, fig:count-timeline. The count of cells in one body across the years: an old round guess, the sharp
2013 figure, and the 2016 range.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-count-timeline", size=(w(0.85), 1.2), aspect="equal",
        alt="A line of time from the 1900s to 2016, with the count of human cells written above each stop. An"
            " old guess near ten to the fourteenth, about one hundred trillion, sits as a faint point with a"
            " question mark. In 2013 a point at 3.72 times ten to the thirteenth, 37.2 trillion, is drawn sharp"
            " with no bar. In 2016 a point at 3 times ten to the thirteenth, 30 trillion, is drawn with a wide"
            " bracket above it.")
def count_timeline(c):
    # the unit of the canvas is one inch
    c.segment((0.0, 0), (4.35, 0), width=1.0, arrow="->")
    c.text((4.35, -0.17), "\\strut time", pos="left", size="footnotesize", color="mutedtext", gap=0)
    # the old guess
    c.point((0.75, 0), color="muted", hollow=True, r=2.6)
    c.text((0.75, -0.17), "\\strut old guess", size="footnotesize", color="mutedtext")
    c.text((0.75, 0.2), "$\\sim\\!10^{14}$ ?", size="small", color="mutedtext")
    # 2013
    c.point((2.2, 0), r=2.6)
    c.text((2.2, -0.17), "\\strut 2013", size="footnotesize")
    c.text((2.2, 0.2), "$3.72\\times10^{13}$", size="small")
    # 2016, with a bar for how far the number may lie either way
    c.point((3.4, 0), color="accent", r=2.6)
    c.text((3.4, -0.17), "\\strut 2016", size="footnotesize", color="accent")
    c.text((3.4, 0.2), "$\\sim\\!3\\times10^{13}$", size="small", color="accent")
    c.segment((3.05, 0.4), (3.75, 0.4), color="accent", width=1.3)
    for x in (3.05, 3.75):
        c.segment((x, 0.33), (x, 0.47), color="accent", width=1.3)
