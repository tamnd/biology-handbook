"""F1, Chapter 15, fig:opening-plate. The mouse and the elephant set by their pace: the small animal with a fast

heart and a short life, the large one with a slow heart and a long life, yet each heart beats about the same number
of times in a whole life.
"""

from _f1_15 import CODE, elephant, heart, mouse, trace, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-15-opening-plate", size=(w(1), 3.1), aspect="auto",
        alt="A mouse on the left drawn small and an elephant on the right drawn large. Above the mouse a fast"
            " flutter trace and the words heart about 600 a minute, lives about 2 years. Above the elephant a slow"
            " wide trace and the words heart about 30 a minute, lives about 65 years. A band across the middle reads"
            " each heart beats about one thousand million times in a life, whatever the size. The small animal lives"
            " fast and dies young, the large one lives slow and long, and the count of heartbeats comes out the"
            " same.")
def opening_plate(c):
    # Mouse, small, on the left.
    mouse(c, 1.6, 2.1, s=1.0)
    trace(c, 0.7, 2.5, 3.5, fast=True)
    c.text((1.6, 1.1), "mouse", pos="center", size="footnotesize")
    c.text((1.6, 0.65), "heart about 600 a minute", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.6, 0.25), "lives about 2 years", pos="center", size="footnotesize", color="mutedtext")

    # Elephant, large, on the right.
    elephant(c, 6.9, 2.1, s=1.3)
    trace(c, 5.9, 8.4, 3.5, fast=False)
    c.text((6.9, 1.0), "elephant", pos="center", size="footnotesize")
    c.text((6.9, 0.55), "heart about 30 a minute", pos="center", size="footnotesize", color="mutedtext")
    c.text((6.9, 0.15), "lives about 65 years", pos="center", size="footnotesize", color="mutedtext")

    # The band that ties them.
    heart(c, 4.25, 3.5, s=0.9)
    c.text((4.25, 2.75), "about one", pos="center", size="footnotesize")
    c.text((4.25, 2.4), "thousand million", pos="center", size="footnotesize")
    c.text((4.25, 2.05), "beats in a life", pos="center", size="footnotesize", color="mutedtext")
