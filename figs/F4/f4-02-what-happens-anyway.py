"""F4, Chapter 2, fig:what-happens-anyway. Why a treated group cannot speak for itself. On the left the whole rise is

read as the treatment. On the right a control group rises most of the way on its own, and only the gap between the two
ends belongs to the treatment.
"""

from _f4_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each a simple before and after chart with a start level on the left and an end level on the right."
       " The left panel, headed treated group only, shows one line that starts low and ends high, with a tall brace on"
       " the right labelled rise, and a tempting note reading all of this is the treatment, with a question mark. The"
       " right panel, headed treated against control, shows two lines from the same low start. The control line rises"
       " most of the way on its own and ends at a middle level. The treated line ends higher. A short brace between"
       " the two end levels is labelled the effect, and a note reads only the gap belongs to the treatment. The figure"
       " shows that the control reveals how much of the rise would have happened anyway.")

START, CTRL_END, TREAT_END = 1.4, 5.0, 6.8


def axes(c):
    c.path([(1.0, 0.8), (1.0, 7.6)], color="mutedtext", width=1.0)
    c.path([(1.0, 0.8), (8.8, 0.8)], color="mutedtext", width=1.0)
    c.text((2.2, 0.3), "before", pos="center", size="scriptsize", color="mutedtext")
    c.text((7.6, 0.3), "after", pos="center", size="scriptsize", color="mutedtext")


@figure("f4-02-what-happens-anyway", size=(w(0.85), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def what_happens_anyway(left, right):
    for c in (left, right):
        axes(c)

    # left: treated group only, the whole rise read as the treatment
    left.path([(2.2, START), (7.6, TREAT_END)], color="accent", width=1.2)
    left.brace((8.2, START), (8.2, TREAT_END), label="rise", math=False)
    left.text((4.6, 7.2), "all of this is the treatment?", pos="center", size="footnotesize")
    left.caption = "treated group only"

    # right: treated against control, only the gap is the effect
    right.path([(2.2, START), (7.6, CTRL_END)], color="muted", width=1.2)
    right.path([(2.2, START), (7.6, TREAT_END)], color="accent", width=1.2)
    right.text((7.2, CTRL_END - 0.4), "control", pos="center", size="scriptsize", color="mutedtext")
    right.text((7.0, TREAT_END + 0.4), "treated", pos="center", size="scriptsize")
    right.brace((8.2, TREAT_END), (8.2, CTRL_END), label="effect", math=False)
    right.text((4.2, 7.3), "only the gap", pos="center", size="footnotesize")
    right.text((4.2, 6.9), "is the treatment", pos="center", size="footnotesize")
    right.caption = "treated against control"
