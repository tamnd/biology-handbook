"""G1, Chapter 4, fig:opening-plate. Morgan's culture of fruit flies in 1910: a crowd of red-eyed flies and the one
white-eyed male that started the chapter. The white-eyed fly is drawn with open eyes and marked.
"""

from _g1_04 import CODE, fly, male, w  # noqa: F401
from bhb.figlib import figure


RED = [(1.3, 4.6), (2.9, 5.0), (4.6, 4.7), (6.2, 5.1), (7.8, 4.6), (9.2, 5.0),
       (2.0, 3.0), (3.7, 2.7), (5.3, 3.1), (8.6, 2.8), (10.0, 3.2)]


@figure("g1-04-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="A crowd of fruit flies drawn from above. Most of them, scattered across the picture, have dark filled"
            " eyes and stand for red-eyed flies. One fly near the lower left has open, unfilled eyes and stands for"
            " the single white-eyed male. An arrow points to it, labelled white-eyed male, 1910. A male glyph, a"
            " circle with an arrow, sits beside that fly. A line of small text reads: one white eye among thousands"
            " of red.")
def opening_plate(c):
    for x, y in RED:
        fly(c, x, y, eye="red", s=0.95)
    # the one white-eyed male, lower left, set a little apart
    wx, wy = 6.6, 1.5
    fly(c, wx, wy, eye="white", s=1.15)
    male(c, wx + 0.9, wy + 0.1, s=0.9)
    c.arrow((wx - 1.8, wy + 0.2), (wx - 0.6, wy + 0.35), color="ink", width=1.0)
    c.text((wx - 1.9, wy + 0.2), "white-eyed", pos="left", size="footnotesize")
    c.text((wx - 1.9, wy - 0.15), "male, 1910", pos="left", size="footnotesize")
    c.text((5.6, 0.2), "one white eye among thousands of red", pos="center",
           size="footnotesize", color="mutedtext")
