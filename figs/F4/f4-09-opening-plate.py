"""F4, Chapter 9, fig:opening-plate. The same six root lengths twice: as the experiment labelled them, and under one
random shuffle of the two tags. The gap between the group means shrinks when the labels are dealt out again.
"""

from _f4_09 import CODE, bracket, deal, frame, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels of the same six root lengths. The left panel, headed what we saw, shows the three control roots as"
       " open circles low on the scale, from eleven to seventeen, and the three treated roots as filled circles high"
       " on the scale, from twenty to twenty-six. A dotted level marks each group mean, fourteen for the control and"
       " twenty-three for the treated, and a bracket between the two means is labelled nine millimetres. The right"
       " panel, headed one shuffle, shows the same six points at the same heights, but the open and filled tags have"
       " been dealt out again at random, so two high points are now open and two low points are now filled. The two"
       " group means have moved close together and the bracket between them is short. If the fertiliser did nothing,"
       " the tags are ours to swap, and most swaps give a small gap.")

@figure("f4-09-opening-plate", size=(w(1.0), 3.1), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    for c, control, treated, gap in ((left, [11, 14, 17], [20, 23, 26], "9 mm"),
                                     (right, [11, 20, 26], [14, 17, 23], "1 mm")):
        frame(c, (0, 3.0), (10, 28), yname=r"\text{root length (mm)}", yticks=(10, 15, 20, 25))
        mc, mt = deal(c, 1.5, control, treated, half=0.45)
        assert f"{abs(mt - mc):.0f} mm" == gap
        # when the two levels are close, the names go one above and one under their level
        close = abs(mt - mc) < 2
        for m, other, word in ((mc, mt, "control"), (mt, mc, "treated")):
            c.text((1.0, m), word, pos=(155 if m > other else 205) if close else "left", color="mutedtext")
        bracket(c, 2.2, min(mc, mt), max(mc, mt), arm=0.1)
        c.text((2.25, (mc + mt) / 2), gap, pos="right", color="accent")
    left.caption = "what we saw"
    right.caption = "one shuffle"
