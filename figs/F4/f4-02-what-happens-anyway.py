"""F4, Chapter 2, fig:what-happens-anyway. Why a treated group cannot speak for itself. On the left the whole rise is

read as the treatment. On the right a control group rises most of the way on its own, and only the gap between the two
ends belongs to the treatment.
"""

from _f4_fair import panel_frame, say, w
from bhb.figlib import figure

ALT = ("Two panels, each a simple before and after chart with a start level on the left and an end level on the"
       " right. The left panel, headed treated group only, shows one line that starts low and ends high, with a tall"
       " brace on the right labelled rise, and a tempting note reading all of this is the treatment, with a question"
       " mark. The right panel, headed treated against control, shows two lines from the same low start. The control"
       " line rises most of the way on its own and ends at a middle level. The treated line ends higher. A short"
       " brace between the two end levels is labelled the effect, a second brace from the start up to the end of the"
       " control is labelled anyway, and a note reads only the gap belongs to the treatment. The figure shows that"
       " the control reveals how much of the rise would have happened anyway.")

SIZE = (w(0.85), 3.0)
BEFORE, AFTER = 2.6, 11.4              # the two times
START, CONTROL, TREATED = 6.2, 14.2, 18.2


@figure("f4-02-what-happens-anyway", size=SIZE, panels=2, cols=2, aspect="equal", alt=ALT)
def what_happens_anyway(left, right):
    for c in (left, right):
        panel_frame(c, *SIZE)
        c.segment((0.4, 3.8), (13.4, 3.8), color="muted", width=1.0)
        for x, words in ((BEFORE, "before"), (AFTER, "after")):
            c.tick((x, 3.8), (0, 1), length=4)
            say(c, x, 2.0, words, color="muted")
            c.segment((x, 4.2), (x, 20.4), color="light", width=0.8)
        c.segment((BEFORE, START), (AFTER, START), color="muted", width=0.8, dash="dashed")
        c.point((BEFORE, START))
        c.segment((BEFORE, START), (AFTER, TREATED), width=1.4)
        c.point((AFTER, TREATED))

    say(left, 9.6, 24.4, "all of this is", "the treatment?")
    left.brace((AFTER + 0.8, TREATED), (AFTER + 0.8, START), amplitude=5)
    say(left, AFTER + 2.4, (START + TREATED) / 2, "rise", pos="right")
    left.caption = "treated group only"

    say(right, 9.6, 24.4, "only the gap", "is the treatment")
    right.segment((BEFORE, START), (AFTER, CONTROL), color="muted", width=1.4)
    right.point((AFTER, CONTROL), color="muted")
    say(right, 4.6, 14.6, "treated")
    say(right, 8.6, 7.6, "control", color="muted")
    right.brace((AFTER + 0.8, TREATED), (AFTER + 0.8, CONTROL), color="accent", amplitude=5)
    say(right, AFTER + 2.4, (CONTROL + TREATED) / 2, "effect", pos="right", color="accent")
    right.brace((AFTER + 0.8, CONTROL - 0.3), (AFTER + 0.8, START), color="muted", amplitude=5)
    say(right, AFTER + 2.4, (START + CONTROL - 0.3) / 2, "anyway", pos="right", color="muted")
    right.caption = "treated against control"
