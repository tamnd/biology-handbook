"""F11, Chapter 1, fig:summary. The five tools of the chapter, with the question of each."""

from _f11_01 import CODE, box, bubble, fork, house, stone, w, words  # noqa: F401
from bhb.figlib import figure, tint


def two_stones(c, x, y):
    stone(c, x - 0.24, y - 0.13, x - 0.02, y + 0.13, "fact", 0.04)
    stone(c, x + 0.03, y - 0.13, x + 0.25, y + 0.13, "value", 0.04)


def two_ways(c, x, y):
    bubble(c, x - 0.2, y, x + 0.2, y + 0.18, tail=0.06)
    for d in (-1, 1):
        c.segment((x + d * 0.07, y), (x + d * 0.2, y - 0.17), color="ink", width=1.1, arrow="->")


def two_houses(c, x, y):
    house(c, x - 0.15, y - 0.13, 0.23)
    house(c, x + 0.15, y - 0.13, 0.23, (True, False))


ROWS = [
    (two_stones, ("fact or value",), ("can I check it?",), ("8 of 100: a fact;", "should: a value")),
    (lambda c, x, y: stone(c, x - 0.16, y - 0.13, x + 0.16, y + 0.13, "missing", 0.04), ("the missing stone",),
     ("what must be added?",), ("what a trial owes", "each woman")),
    (two_ways, ("one word,", "two meanings"), ("which meaning", "today?"), ("standard of care: known", "best, or usual here")),
    (two_houses, ("a near case,", "a counterexample"), ("what if one thing", "changes?"), ("Paris, a low price,", "an itch")),
    (fork, ("the fork",), ("where do we part?",), ("best known, or", "no less than now")),
]
X = (0.7, 1.98, 3.45)
STEP = 0.5


@figure("f11-01-summary", size=(w(1), 2.95), aspect="equal",
        alt="A table of five rows: the tool, its question, and the trials of 1997. Fact or value: can I "
            "check it? 8 of 100: a fact; should: a value. The missing stone: what must be added? What a "
            "trial owes each woman. One word, two meanings: which meaning today? Standard of care: known "
            "best, or usual here. A near case, a counterexample: what if one thing changes? Paris, a low "
            "price, an itch. The fork: where do we part? Best known, or no less than now.")
def summary(c):
    top = 5 * STEP
    box(c, 0.02, top, 5.27, top + 0.32, fill=tint("ink", 0.9))
    for x, head in zip(X, ("the tool", "the question", "in the trials of 1997")):
        words(c, x, top + 0.16, head)
    for k, (icon, *cells) in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0.02, y - STEP / 2, 5.27, y + STEP / 2, color="muted", width=0.7)
        icon(c, 0.34, y)
        for x, lines in zip(X, cells):
            words(c, x, y + 0.083 * (len(lines) - 1), lines)
