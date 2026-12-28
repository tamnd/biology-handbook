"""F4, Chapter 2, fig:before-after. The before-and-after trap against a concurrent control. Following one group across

time confuses the treatment with the time. A control group run beside the treated group shows how much the time alone
would change things, so only the extra change belongs to the treatment.
"""

from _f4_fair import panel_frame, say, w
from bhb.figlib import figure

ALT = ("Two panels contrasting a weak and a fair design. The left panel is headed before and after, one group. A"
       " single timeline runs left to right from a before measurement to an after measurement, with the treatment"
       " given in the middle, and the whole change across the timeline is bracketed and labelled claimed as the"
       " treatment. A warning note reads time changed too. The right panel is headed concurrent control. Two"
       " timelines run side by side across the same stretch of time from the same start. The top one is the treated"
       " group and the bottom one is the control group. Both rise with time, but the treated one rises more. A brace"
       " between the two end points is labelled the effect, with a note reading time changed both, so only the extra"
       " change is the treatment.")

SIZE = (w(0.95), 3.1)
BEFORE, AFTER = 3.0, 13.4              # the two times
START, CONTROL, TREATED = 9.6, 14.6, 20.0


@figure("f4-02-before-after", size=SIZE, panels=2, cols=2, aspect="equal", alt=ALT)
def before_after(left, right):
    for c in (left, right):
        wide, _ = panel_frame(c, *SIZE)
        c.segment((0.4, 3.6), (wide - 0.3, 3.6), color="muted", width=1.0, arrow="->")
        say(c, wide - 2.4, 1.9, "time", color="muted")
        for x, words in ((BEFORE, "before"), (AFTER, "after")):
            c.tick((x, 3.6), (0, 1), length=4)
            say(c, x, 1.9, words, color="muted")
        c.segment((BEFORE, START), (AFTER, TREATED), width=1.4)
        c.point((BEFORE, START))
        c.point((AFTER, TREATED))
        mid = (BEFORE + AFTER) / 2
        say(c, mid, 24.0, "treatment given")
        c.segment((mid, 22.6), (mid, (START + TREATED) / 2 + 0.7), width=1.0, arrow="->")

    left.brace((AFTER + 0.8, TREATED), (AFTER + 0.8, START), amplitude=5)
    say(left, AFTER + 2.4, (START + TREATED) / 2 + 1.6, "claimed", "as the", "treatment", pos="right")
    say(left, wide / 2, 6.0, "but time changed too", color="accent")
    left.caption = "before and after, one group"

    right.segment((BEFORE, START), (AFTER, CONTROL), color="muted", width=1.4)
    right.point((AFTER, CONTROL), color="muted")
    say(right, 3.4, 14.4, "treated")
    say(right, 10.9, 10.2, "control", color="muted")
    right.brace((AFTER + 0.8, TREATED), (AFTER + 0.8, CONTROL), color="accent", amplitude=5)
    say(right, AFTER + 2.4, (CONTROL + TREATED) / 2, "effect", pos="right", color="accent")
    say(right, wide / 2, 7.2, "time changed both, so only the", "extra change is the treatment")
    right.caption = "concurrent control"
