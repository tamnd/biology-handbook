"""F4, Chapter 1, fig:from-question-to-test. Sharpening a question in two moves: name the comparison, then name a

measure an instrument settles. A woolly claim at the top becomes a sharp, testable question at the bottom.
"""

from _f4_01 import CODE, box, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A flow of three steps, top to bottom, that sharpens a question. The first box, at the top, holds a woolly"
       " claim, does the plant food help the seedlings, with the word help circled as unclear. A downward arrow"
       " labelled name the comparison leads to the second box, fed seedlings against unfed seedlings grown beside"
       " them. A second downward arrow labelled name the measure leads to the third box, the final box, which holds"
       " the sharp question, do fed seedlings reach a greater height in centimetres after two weeks than unfed"
       " seedlings. A short note beside the last box reads now an experiment can answer it.")

HW = 4.2


@figure("f4-01-from-question-to-test", size=(w(0.9), 3.3), aspect="auto", alt=ALT)
def from_question_to_test(c):
    box(c, 5.0, 9.0, HW, 0.95, fill="white")
    c.text((5.0, 9.3), "does the plant food", pos="center", size="footnotesize")
    c.text((5.0, 8.7), "help the seedlings?", pos="center", size="footnotesize")
    c.circle((6.05, 8.7), 0.5, color="accent", width=0.9)

    c.path([(5.0, 8.0), (5.0, 6.7)], color="muted", width=1.1, arrow="->")
    c.text((5.2, 7.35), "name the comparison", pos="right", size="scriptsize", color="mutedtext")

    box(c, 5.0, 5.7, HW, 0.95, fill="white")
    c.text((5.0, 6.0), "fed seedlings against unfed", pos="center", size="footnotesize")
    c.text((5.0, 5.4), "seedlings grown beside them", pos="center", size="footnotesize")

    c.path([(5.0, 4.7), (5.0, 3.4)], color="muted", width=1.1, arrow="->")
    c.text((5.2, 4.05), "name the measure", pos="right", size="scriptsize", color="mutedtext")

    box(c, 5.0, 2.3, HW, 1.05, fill="white")
    c.text((5.0, 2.65), "do fed seedlings reach a greater", pos="center", size="footnotesize")
    c.text((5.0, 1.95), "height in cm after two weeks?", pos="center", size="footnotesize")

    c.text((5.0, 0.7), "now an experiment can answer it", pos="center", size="scriptsize", color="mutedtext")
