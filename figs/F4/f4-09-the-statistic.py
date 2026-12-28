"""F4, Chapter 9, fig:the-statistic. The test statistic for the measured data: the difference of the two group means,
read as the distance between the control level and the treated level.
"""

from _f4_09 import CODE, CONTROL, TREAT, bracket, deal, frame, w  # noqa: F401
from bhb.figlib import figure

ALT = ("One panel of the six root lengths on a scale from ten to twenty-eight millimetres. The three control roots,"
       " 11, 14 and 17, are open circles low on the scale; the three treated roots, 20, 23 and 26, are filled circles"
       " high on the scale. A dotted horizontal line runs across the control group at its mean of fourteen and another"
       " across the treated group at its mean of twenty-three. A bracket on the right spans the two mean lines and is"
       " labelled difference, nine millimetres. The statistic is the distance between the two levels.")

@figure("f4-09-the-statistic", size=(w(0.85), 3.1), aspect="auto", alt=ALT)
def the_statistic(c):
    frame(c, (0, 4.0), (10, 28), yname=r"\text{root length (mm)}", yticks=(10, 15, 20, 25))
    mc, mt = deal(c, 2.1, CONTROL, TREAT, half=0.55)
    assert (mc, mt) == (14, 23)
    c.text((1.5, mc), "control mean", pos="left", color="mutedtext")
    c.text((1.5, mt), "treated mean", pos="left", color="mutedtext")
    bracket(c, 2.95, mc, mt, arm=0.1)
    c.text((3.0, (mc + mt) / 2 + 0.75), "difference", pos="right", color="accent")
    c.text((3.0, (mc + mt) / 2 - 0.75), "9 mm", pos="right", color="accent")
