"""F4, Chapter 2, fig:before-after. The before-and-after trap against a concurrent control. Following one group across

time confuses the treatment with the time. A control group run beside the treated group shows how much the time alone
would change things, so only the extra change belongs to the treatment.
"""

from _f4_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels contrasting a weak and a fair design. The left panel is headed before and after, one group. A"
       " single timeline runs left to right from a before measurement to an after measurement, with the treatment"
       " given in the middle, and the whole change across the timeline is bracketed and labelled claimed as the"
       " treatment. A warning note reads time changed too. The right panel is headed concurrent control. Two timelines"
       " run side by side across the same stretch of time from the same start. The top one is the treated group and"
       " the bottom one is the control group. Both rise with time, but the treated one rises more. A brace between the"
       " two end points is labelled the effect, with a note reading time changed both, so only the extra change is the"
       " treatment.")


@figure("f4-02-before-after", size=(w(0.85), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def before_after(left, right):
    # left: one group followed across time
    left.path([(1.0, 0.9), (8.8, 0.9)], color="mutedtext", width=1.0, arrow="->")
    left.text((8.8, 0.4), "time", pos="center", size="scriptsize", color="mutedtext")
    left.path([(1.6, 2.2), (8.2, 6.6)], color="accent", width=1.2)
    left.point((1.6, 2.2), r=2.0)
    left.point((8.2, 6.6), r=2.0)
    left.text((1.6, 1.6), "before", pos="center", size="scriptsize", color="mutedtext")
    left.text((8.2, 7.2), "after", pos="center", size="scriptsize", color="mutedtext")
    left.path([(4.9, 0.9), (4.9, 4.4)], color="muted", width=0.8, dash="dashed")
    left.text((4.9, 7.6), "treatment given", pos="center", size="scriptsize", color="mutedtext")
    left.brace((8.7, 2.2), (8.7, 6.6), label="claimed as", math=False)
    left.text((9.4, 5.0), "the treatment", pos="center", size="scriptsize")
    left.text((4.0, 4.0), "but time changed too", pos="center", size="footnotesize")
    left.caption = "before and after, one group"

    # right: a control group run beside the treated group
    right.path([(1.0, 0.9), (8.8, 0.9)], color="mutedtext", width=1.0, arrow="->")
    right.text((8.8, 0.4), "time", pos="center", size="scriptsize", color="mutedtext")
    right.path([(1.6, 2.2), (8.0, 6.6)], color="accent", width=1.2)
    right.path([(1.6, 2.2), (8.0, 4.9)], color="muted", width=1.2)
    right.point((1.6, 2.2), r=2.0)
    right.text((7.6, 7.1), "treated", pos="center", size="scriptsize")
    right.text((7.6, 4.4), "control", pos="center", size="scriptsize", color="mutedtext")
    right.brace((8.5, 6.6), (8.5, 4.9), label="effect", math=False)
    right.text((4.2, 7.5), "time changed both", pos="center", size="footnotesize")
    right.caption = "concurrent control"
