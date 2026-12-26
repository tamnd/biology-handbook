"""F4, Chapter 9, fig:the-statistic. The test statistic for the measured data: the difference of the two group means,
read as the distance between the control level and the treated level.
"""

from _f4_09 import CODE, labelled_column, w, ymap  # noqa: F401
from bhb.figlib import figure

ALT = ("One panel of the six root lengths on a scale from ten to twenty-eight millimetres. The three control roots,"
       " 11, 14 and 17, are open circles low on the scale; the three treated roots, 20, 23 and 26, are filled circles"
       " high on the scale. A short horizontal line runs across the control group at its mean of fourteen and another"
       " across the treated group at its mean of twenty-three. A bracket on the right spans the two mean lines and is"
       " labelled difference of means, nine millimetres. The statistic is the distance between the two levels.")

VLO, VHI, Y0, Y1 = 9, 27, 0.6, 5.6
X = 1.1


@figure("f4-09-the-statistic", size=(w(0.75), 3.1), aspect="auto", alt=ALT)
def the_statistic(c):
    c.axes(0, 3.0, VLO, VHI, xlabel="", ylabel=r"\text{root length}", xticks=(), yticks=(9, 18, 27))
    labelled_column(c, X, [11, 14, 17], [20, 23, 26], VLO, VHI, Y0, Y1, half=0.7)
    yc = ymap(14, VLO, VHI, Y0, Y1)
    yt = ymap(23, VLO, VHI, Y0, Y1)
    c.text((0.45, yc), "control mean", pos="left", size="scriptsize", color="mutedtext")
    c.text((0.45, yt), "treated mean", pos="left", size="scriptsize", color="mutedtext")
    c.path([(2.1, yc), (2.1, yt)], color="accent", width=1.1, arrow="<->")
    c.text((2.2, (yc + yt) / 2), "difference", pos="right", size="scriptsize", color="accent")
    c.text((2.2, (yc + yt) / 2 - 0.5), "9 mm", pos="right", size="scriptsize", color="accent")
