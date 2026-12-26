"""F4, Chapter 9, fig:opening-plate. The same six root lengths twice: as the experiment labelled them, and under one
random shuffle of the two tags. The gap between the group means shrinks when the labels are dealt out again.
"""

from _f4_09 import CODE, labelled_column, mean, w, ymap  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels of the same six root lengths. The left panel, headed what we saw, shows the three control roots as"
       " open circles low on the scale, near eleven to seventeen, and the three treated roots as filled circles high"
       " on the scale, near twenty to twenty-six. A short tick marks each group mean, fourteen for the control and"
       " twenty-three for the treated, and a bracket between the two means is labelled nine millimetres. The right"
       " panel, headed one shuffle, shows the same six points at the same heights, but the open and filled tags have"
       " been dealt out again at random, so two high points are now open and two low points are now filled. The two"
       " group means have moved close together and the bracket between them is short. If the fertiliser did nothing,"
       " the tags are ours to swap, and most swaps give a small gap.")

VLO, VHI, Y0, Y1 = 9, 27, 0.6, 5.6
X = 1.0


def panel(c, control, treated, gap_label):
    c.axes(0, 2.4, VLO, VHI, xlabel="", ylabel=r"\text{root length}", xticks=(), yticks=(9, 18, 27))
    mc, mt = labelled_column(c, X, control, treated, VLO, VHI, Y0, Y1, half=0.55)
    ylo = ymap(min(mc, mt), VLO, VHI, Y0, Y1)
    yhi = ymap(max(mc, mt), VLO, VHI, Y0, Y1)
    c.path([(1.75, ylo), (1.75, yhi)], color="accent", width=1.1, arrow="<->")
    c.text((1.82, (ylo + yhi) / 2), gap_label, pos="right", size="scriptsize", color="accent")


@figure("f4-09-opening-plate", size=(w(0.97), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    panel(left, [11, 14, 17], [20, 23, 26], "9 mm")
    left.text((0.42, ymap(14, VLO, VHI, Y0, Y1)), "control", pos="left", size="scriptsize", color="mutedtext")
    left.text((0.42, ymap(23, VLO, VHI, Y0, Y1)), "treated", pos="left", size="scriptsize", color="mutedtext")
    left.caption = "what we saw"

    panel(right, [11, 20, 26], [14, 17, 23], "1 mm")
    right.caption = "one shuffle"
