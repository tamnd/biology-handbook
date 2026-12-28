"""F4, Chapter 1, fig:from-question-to-test. Sharpening a question in two moves: name the comparison, then name a

measure an instrument settles. A woolly claim at the top becomes a sharp, testable question at the bottom.
"""

import math

from _f4_fair import box, frame, say, w
from bhb.figlib import figure

ALT = ("A flow of three steps, top to bottom, that sharpens a question. The first box, at the top, holds a woolly"
       " claim, does the plant food help the seedlings, with the word help circled as unclear. A downward arrow"
       " labelled name the comparison leads to the second box, fed seedlings against unfed seedlings grown beside"
       " them. A second downward arrow labelled name the measure leads to the third box, the final box, which holds"
       " the sharp question, do fed seedlings reach a greater height in centimetres after two weeks than unfed"
       " seedlings. A short note below the last box reads now an experiment can answer it.")

SIZE = (w(0.9), 3.3)


@figure("f4-01-from-question-to-test", size=SIZE, aspect="equal", alt=ALT)
def from_question_to_test(c):
    wide, _ = frame(c, *SIZE)
    mid = wide / 2
    left, right = mid - 20.5, mid + 20.5

    # the woolly claim: one line in three parts, so that the ring lies round the word that is unclear
    box(c, left, 27.0, right, 31.6)
    word = mid + 1.2
    say(c, word - 2.7, 29.3, "does the plant food", pos="left")
    say(c, word, 29.3, "help")
    say(c, word + 2.7, 29.3, "the seedlings?", pos="right")
    ring = [(word + 2.2 * math.cos(math.pi * k / 24), 29.3 + 1.45 * math.sin(math.pi * k / 24)) for k in range(48)]
    c.path(ring, color="accent", width=1.2, closed=True)

    c.segment((mid, 26.8), (mid, 21.9), width=1.1, arrow="->")
    say(c, mid + 1.2, 24.5, "name the comparison", pos="right")
    box(c, left, 16.2, right, 21.7)
    say(c, mid, 19.8, "fed seedlings against unfed", "seedlings grown beside them")

    c.segment((mid, 16.0), (mid, 11.1), width=1.1, arrow="->")
    say(c, mid + 1.2, 13.7, "name the measure", pos="right")
    box(c, left, 4.4, right, 10.9, color="accent", width=1.3)
    say(c, mid, 8.5, "do fed seedlings reach a greater height in cm", "after two weeks than unfed seedlings?")
    say(c, mid, 1.9, "now an experiment can answer it", color="muted")
