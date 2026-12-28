"""F4, Chapter 15, fig:opening-plate. Two studies of the same true effect, a small one and a large one, each shown
as two group means with bars of one standard error, for a standard deviation of 4 g. The small study's bars
overlap and it misses the effect; the large study's bars clear apart and it catches it. Same truth, two sizes.
"""

import math

from _f4_15 import CODE, errbar, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels side by side, both on the same scale of mass in grams from thirty-six to forty-six. Each panel"
       " shows two points, a control and a treated group, each with a bar of one standard error. In the left panel, headed a"
       " small study of five in each group, the two bars are long and overlap, and a note reads bars overlap, effect"
       " missed. In the right panel, headed a large study of sixty in each group, the two bars are short and"
       " stand clear apart, and a note reads bars clear, effect caught. The true means are the same in both panels,"
       " a control near forty and a treated near forty-two. A heading reads the same true effect, two sizes.")

YB, VLO, SCALE = 0.8, 36.0, 0.30
CTRL, TREAT = 40.0, 42.0
SD, N_SMALL, N_LARGE = 4.0, 5, 60
SE_SMALL, SE_LARGE = SD / math.sqrt(N_SMALL), SD / math.sqrt(N_LARGE)


@figure("f4-15-opening-plate", size=(w(0.96), 3.2), aspect="auto", alt=ALT)
def opening_plate(c):
    c.text((4.9, 4.55), "the same true effect, two sizes", pos="center", size="footnotesize")

    # shared value scale on the far left
    c.segment((0.5, YB), (0.5, YB + 10 * SCALE), color="mutedtext", width=0.9)
    for v in (38, 42, 46):
        y = YB + (v - VLO) * SCALE
        c.segment((0.4, y), (0.5, y), color="mutedtext", width=0.9)
        c.text((0.35, y), str(v), pos="left", size="scriptsize", color="mutedtext")
    c.text((0.2, YB + 10 * SCALE + 0.55), "mass / g", pos="right", size="scriptsize", color="mutedtext")

    # left panel: the small study, wide bars that overlap
    c.text((2.3, YB + 10 * SCALE + 0.2), "a small study (n = 5)", pos="center", size="scriptsize")
    errbar(c, 1.7, CTRL, SE_SMALL, YB, VLO, SCALE)
    errbar(c, 2.9, TREAT, SE_SMALL, YB, VLO, SCALE, color="accent")
    c.text((1.7, YB - 0.1), "control", pos="below", size="scriptsize", color="mutedtext")
    c.text((2.9, YB - 0.1), "treated", pos="below", size="scriptsize", color="mutedtext")
    c.text((2.3, YB - 0.75), "bars overlap, effect missed", pos="center", size="scriptsize", color="mutedtext")

    # right panel: the large study, narrow bars that clear apart
    c.text((7.2, YB + 10 * SCALE + 0.2), "a large study (n = 60)", pos="center", size="scriptsize")
    errbar(c, 6.6, CTRL, SE_LARGE, YB, VLO, SCALE)
    errbar(c, 7.8, TREAT, SE_LARGE, YB, VLO, SCALE, color="accent")
    c.text((6.6, YB - 0.1), "control", pos="below", size="scriptsize", color="mutedtext")
    c.text((7.8, YB - 0.1), "treated", pos="below", size="scriptsize", color="mutedtext")
    c.text((7.2, YB - 0.75), "bars clear, effect caught", pos="center", size="scriptsize", color="mutedtext")
