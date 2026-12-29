"""F11, Chapter 8, fig:summary. Five levels, the question of each one, and what the chapter found."""

import math

from _f11_08 import CODE, box, globe, inch, mouse, w, words  # noqa: F401
from bhb.figlib import figure, tint

FUR = tint("series2", 0.55)


def nerve(c, x, y):
    for a in (100, 140, 180, 220, 260):
        r = math.radians(a)
        c.segment((x - 0.14, y), (x - 0.14 + 0.13 * math.cos(r), y + 0.13 * math.sin(r)), color="ink", width=0.9)
    c.spline([(x - 0.14, y), (x, y + 0.03), (x + 0.1, y - 0.02), (x + 0.24, y)], color="ink", width=1.3)
    for d in (-1, 1):
        c.segment((x + 0.24, y), (x + 0.3, y + d * 0.06), color="ink", width=0.9)
    c.circle((x - 0.14, y), 0.06, color="ink", width=0.9, fill=FUR)


def pairs(c, x, y):
    for k in range(3):
        h = y + 0.12 - 0.12 * k
        c.segment((x - 0.12, h), (x + 0.12, h), color="ink", width=1.1)
        for d in (-1, 1):
            c.circle((x + d * 0.12, h), 0.045, color="ink", width=0.8, fill=tint("series2", 0.45 if d < 0 else 0.85))


def bars(c, x, y):
    for i, h in enumerate((0.3, 0.26, 0.23, 0.19)):
        box(c, x - 0.24 + 0.13 * i, y - 0.15, x - 0.15 + 0.13 * i, y - 0.15 + h, fill=FUR, width=0.8)


ROWS = [
    (nerve, ("a nerve cell",), ("is damage", "signalled?"), ("in mouse, trout and", "octopus: yes")),
    (lambda c, x, y: mouse(c, x + 0.03, y - 0.13, 0.76), ("one animal",), ("does it feel,", "and how much?"),
     ("five levels, and", "a point to stop")),
    (pairs, ("one study",), ("with fewer?",), ("1 minus r times as", "many, in pairs")),
    (bars, ("one country",), ("who counts?",), ("70 of 100 are mice,", "15 are fish")),
    (lambda c, x, y: globe(c, x, y, 0.17), ("the world",), ("must it be", "an animal?"),
     ("for the eye no longer,", "for sleep still")),
]
X = (0.76, 1.95, 3.35)
STEP = 0.46


@figure("f11-08-summary", size=(w(1), 2.7), aspect="equal",
        alt="A table of five rows and three columns. The columns are headed: the level, the question, what we found. "
            "Row one, a nerve cell: is damage signalled? In mouse, trout and octopus, yes. Row two, one animal: does it "
            "feel, and how much? Five levels, and a point to stop. Row three, one study: with fewer? One minus r times "
            "as many, in pairs. Row four, one country: who counts? 70 of 100 are mice, 15 are fish. Row five, the "
            "world: must it be an animal? For the eye no longer, for sleep still. Beside each row stands a small "
            "drawing.")
def summary(c):
    inch(c)
    top = 5 * STEP
    box(c, 0.02, top, 5.27, top + 0.32, fill=tint("ink", 0.9))
    for x, name in zip(X, ("the level", "the question", "what we found")):
        words(c, x, top + 0.16, name)
    for k, (icon, *cells) in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0.02, y - STEP / 2, 5.27, y + STEP / 2, color="muted", width=0.7)
        icon(c, 0.36, y)
        for x, lines in zip(X, cells):
            words(c, x, y + 0.083 * (len(lines) - 1), lines)
