"""F4, Chapter 2, fig:summary. The chapter in one picture. One pool of alike units splits into a treated group and a

control group under the same time and place. Three panels name the three kinds of control, and the effect is the
difference between the treated group and the control.
"""

from _f4_02 import CODE, box, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single picture of the controlled comparison. In the middle, one pool of alike units splits into a treated"
       " group and a control group, side by side under one clock and one sun to show the same time and place. The"
       " treated group gets the active thing. Three small panels name the three controls below. The untreated"
       " control, a plain group, labelled shows what time would do. The blank, a matched but empty treatment, labelled"
       " gives the act of treating without the active thing. The positive control, a known cure with a clear effect,"
       " labelled proves the test could see an effect. At the bottom, a two-headed arrow between the treated group and"
       " the control is labelled the effect is the difference. A banner across the top reads what would have happened"
       " anyway.")


@figure("f4-02-summary", size=(w(0.7), 3.6), aspect="auto", alt=ALT)
def summary(c):
    c.rounded_rect(0.6, 9.3, 9.4, 10.0, 0.1, color="ink", width=1.0)
    c.text((5.0, 9.65), "what would have happened anyway", pos="center", size="footnotesize")

    # one pool splits into treated and control, under one clock and sun
    c.text((5.0, 8.6), "same time and place", pos="center", size="scriptsize", color="mutedtext")
    box(c, 5.0, 7.9, 1.2, 0.4, color="ink")
    c.text((5.0, 7.9), "one pool of alike units", pos="center", size="scriptsize")
    c.path([(5.0, 7.5), (3.0, 6.8)], color="muted", width=1.0, arrow="->")
    c.path([(5.0, 7.5), (7.0, 6.8)], color="muted", width=1.0, arrow="->")
    box(c, 3.0, 6.4, 1.1, 0.4, color="ink")
    c.text((3.0, 6.4), "treated", pos="center", size="scriptsize")
    box(c, 7.0, 6.4, 1.1, 0.4, color="ink")
    c.text((7.0, 6.4), "control", pos="center", size="scriptsize")
    c.path([(4.1, 6.4), (5.9, 6.4)], color="ink", width=1.0, arrow="<->")
    c.text((5.0, 5.7), "the effect is the difference", pos="center", size="footnotesize")

    # three panels naming the three controls
    panels = [
        (1.9, "untreated", "shows what time would do"),
        (5.0, "blank", "treating without the active thing"),
        (8.1, "positive", "proves the test could see it"),
    ]
    for x, name, note in panels:
        c.rounded_rect(x - 1.45, 2.6, x + 1.45, 4.6, 0.1, color="mutedtext", width=0.9)
        c.text((x, 4.1), name, pos="center", size="footnotesize")
        c.text((x, 3.3), note, pos="center", size="scriptsize", color="mutedtext")
    c.text((5.0, 1.9), "three controls, three jobs", pos="center", size="scriptsize", color="mutedtext")
