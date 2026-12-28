"""F4, Chapter 2, fig:summary. The chapter in one picture. One pool of alike units splits into a treated group and a

control group under the same time and place. Three panels name the three kinds of control, and the effect is the
difference between the treated group and the control.
"""

from _f4_fair import box, clock, dish, fork, frame, pill, say, sun, tray, w
from bhb.figlib import figure

ALT = ("A single picture of the controlled comparison. In the middle, one pool of alike units splits into a treated"
       " group and a control group, side by side under one clock and one sun to show the same time and place. The"
       " treated group gets the active thing. Three small panels name the three controls below. The untreated"
       " control, a plain group, labelled shows what time would do. The blank, a matched but empty treatment,"
       " labelled gives the act of treating without the active thing. The positive control, a known cure with a clear"
       " effect, labelled proves the test could see an effect. A two-headed arrow between the treated group and the"
       " control is labelled the effect is the difference. A banner across the top reads what would have happened"
       " anyway.")

SIZE = (w(0.7), 3.6)


@figure("f4-02-summary", size=SIZE, aspect="equal", alt=ALT)
def summary(c):
    wide, high = frame(c, *SIZE)
    mid = wide / 2
    left, right = mid - 8.4, mid + 8.4
    box(c, 0.1, high - 2.9, wide - 0.1, high - 0.1)
    say(c, mid, high - 1.5, "what would have happened anyway")

    # one pool, two groups, the same time and place
    box(c, mid - 9.0, 27.0, mid + 9.0, 30.0)
    say(c, mid, 28.5, "one pool of alike units")
    fork(c, mid, 26.8, left, right, 22.6)
    say(c, mid, 23.6, "same time and place", color="muted")
    box(c, left - 5.0, 19.3, left + 5.0, 22.3)
    pill(c, left - 2.9, 20.8, half=1.3, r=0.6)
    say(c, left + 1.4, 20.8, "treated")
    box(c, right - 5.0, 19.3, right + 5.0, 22.3)
    say(c, right, 20.8, "control")
    c.segment((left + 5.3, 20.8), (right - 5.3, 20.8), color="accent", width=1.3, arrow="<->")
    say(c, mid, 17.6, "the effect is the difference")
    sun(c, 2.3, 26.0)
    clock(c, wide - 2.1, 26.0)

    # the three controls
    say(c, mid, 14.8, "three controls, three jobs", color="muted")
    half = 5.6
    for x, name, job in ((half + 0.1, "untreated", ("shows what", "time would do")),
                         (mid, "blank", ("the act of treating", "without the", "active thing")),
                         (wide - half - 0.1, "positive", ("proves the test", "could see it"))):
        box(c, x - half, 0.1, x + half, 13.2, color="muted", width=0.9)
        say(c, x, 11.7, name)
        say(c, x, 5.0 if len(job) == 2 else 5.0, *job, color="muted")
    tray(c, half + 0.1, 6.8, [2.0] * 3, half=2.0, deep=1.3)
    pill(c, mid, 8.5, full=False)
    dish(c, wide - half - 0.1, 8.5, r=1.7)
