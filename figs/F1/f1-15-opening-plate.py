"""F1, Chapter 15, fig:opening-plate. The mouse and the elephant set by their pace: the small animal with a fast
heart and a short life, the large one with a slow heart and a long life, yet the two hearts beat the same number of
times in a whole life, within a factor of two.
"""

from _f1_15 import CODE, elephant, heart, mouse, trace, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-15-opening-plate", size=(w(1), 2.5), aspect="equal",
        alt="A mouse on the left and an elephant on the right, drawn small and large. Above the mouse is a"
            " pulse line with forty close spikes, and below it the words heart about 600 a minute, lives about 2"
            " years, about 0.6 thousand million beats. Above the elephant is a pulse line with two spikes for the same four seconds, and below it"
            " the words heart about 30 a minute, lives about 65 years, about 1 thousand million beats. Between"
            " them is a heart, with the words beats in a life, the same within a factor of two.")
def opening_plate(c):
    # the unit of the canvas is one inch
    trace(c, 0.05, 1.65, 2.25, 40)
    trace(c, 3.6, 5.2, 2.25, 2)
    c.text((2.62, 2.32), "\\strut the same four seconds", pos="center", size="footnotesize", color="mutedtext")
    mouse(c, 0.95, 0.75, 0.62)
    elephant(c, 4.3, 0.75, 1.15)
    for x, lines in ((0.85, ("mouse", "heart about 600 a minute", "lives about 2 years",
                             "about 0.6 thousand million beats")),
                     (4.4, ("elephant", "heart about 30 a minute", "lives about 65 years",
                            "about 1 thousand million beats"))):
        for k, words in enumerate(lines):
            c.text((x, 0.54 - 0.18 * k), "\\strut " + words, pos="center", size="footnotesize",
                   color="mutedtext" if k else "ink")
    # what ties them
    heart(c, 2.55, 1.72, s=0.75)
    for k, words in enumerate(("beats in a life:", "the same within", "a factor of two")):
        c.text((2.55, 1.3 - 0.18 * k), "\\strut " + words, pos="center", size="footnotesize")
