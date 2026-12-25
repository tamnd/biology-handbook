"""F4, Chapter 1, fig:chapter-map. The path of the chapter: from the hidden comparison, through the fair test and

the tangle of two causes, to the sharp question and the line around what an experiment can settle.
"""

import math

from _f4_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def two_seedlings(c, x, y):
    for dx in (-0.12, 0.12):
        c.segment((x + dx, y - 0.14), (x + dx, y + 0.16), width=0.9)
        c.circle((x + dx, y + 0.18), 0.06, width=0.8)


def one_spoon(c, x, y):
    c.segment((x - 0.2, y - 0.16), (x + 0.2, y - 0.16), width=0.9)
    c.circle((x, y + 0.12), 0.08, width=0.9)
    c.segment((x, y + 0.04), (x, y - 0.14), width=0.9)


def two_arrows(c, x, y):
    c.path([(x - 0.2, y + 0.18), (x, y - 0.14)], width=0.9, arrow="->")
    c.path([(x + 0.2, y + 0.18), (x, y - 0.14)], width=0.9, arrow="->")


def ruler_icon(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.2, x - 0.02, y + 0.2, 0.03, width=0.9)
    for k in range(-1, 2):
        c.segment((x - 0.02, y + k * 0.1), (x - 0.1, y + k * 0.1), width=0.7)
    c.segment((x + 0.14, y - 0.18), (x + 0.14, y + 0.18), width=0.9)
    c.circle((x + 0.14, y + 0.2), 0.05, width=0.8)


def crossed_flask(c, x, y):
    c.path([(x - 0.06, y + 0.2), (x - 0.06, y + 0.02), (x - 0.18, y - 0.18),
            (x + 0.18, y - 0.18), (x + 0.06, y + 0.02), (x + 0.06, y + 0.2)], width=0.9)
    c.segment((x - 0.2, y + 0.2), (x + 0.2, y - 0.2), color="accent", width=1.1)


STOPS = [
    (1.0, two_seedlings, "1", ["The hidden", "comparison"]),
    (3.0, one_spoon, "2", ["Change", "one thing"]),
    (5.0, two_arrows, "3", ["When causes", "tangle"]),
    (7.0, ruler_icon, "4", ["From woolly", "to sharp"]),
    (9.0, crossed_flask, "5", ["What it cannot", "settle"]),
]


@figure("f4-01-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, the hidden comparison,"
            " two seedlings side by side. Two, change one thing, a single spoon above one of two equal trays. Three,"
            " when causes tangle, two arrows meeting at one point. Four, from woolly to sharp, a ruler measuring a"
            " plant. Five, what an experiment cannot settle, a crossed-out flask. The first two stops build the fair"
            " test, the next two show how a question goes wrong, and the last draws the line around what an"
            " experiment can do.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
