"""F6, Chapter 13, fig:f6-13-halving (03-a-better-place-to-look.md). A binary search among seven cards."""

from _f6_13 import GONE, NEW, code, rect, say, w
from bhb.figlib import figure, tint

CARDS = ["AC", "CA", "CC", "GT", "TA", "TG", "TT"]
W, H = w(1), 2.66
S = 0.43


def looks(word):
    """The steps of findSorted: low, high and middle of each look."""
    low, high, steps = 0, len(CARDS), []
    while low < high:
        middle = (low + high) // 2
        steps.append((low, high, middle))
        if CARDS[middle] == word:
            break
        low, high = (middle + 1, high) if CARDS[middle] < word else (low, middle)
    return steps


@figure("f6-13-halving", size=(W, H), aspect="equal",
        alt="Three rows of the same seven cards in order: AC, CA, CC, GT, TA, TG, TT. In the first row the middle card GT is "
            "marked, and the word TA stands later. In the second row the first four cards are grey and TG is marked, and TA "
            "stands earlier. In the third row only TA is left and it fits.")
def halving(c):
    c.view(0, W, 0, H)
    x0 = 0.70
    steps = looks("TA")
    assert steps == [(0, 7, 3), (4, 7, 5), (4, 5, 4)]
    for k, ((low, high, middle), note) in enumerate(zip(steps, ("TA is later", "TA is earlier", "TA fits"))):
        y = 2.20 - 0.90 * k
        say(c, 0.04, y + 0.17, f"look {k + 1}", pos="right")
        for i, word in enumerate(CARDS):
            inside = low <= i < high
            mark = i == middle
            rect(c, x0 + i * S + 0.015, y, S - 0.03, 0.34, fill=NEW if mark else "white" if inside else GONE, color="ink" if inside else tint("ink", 0.6), width=1.8 if mark else 0.8)
            code(c, x0 + (i + 0.5) * S, y + 0.17, word, color="ink" if inside else "muted")
        code(c, x0 + (low + 0.5) * S, y - 0.14, "low")
        code(c, x0 + (high + 0.5) * S, y - 0.14, "high")
        say(c, 4.12, y + 0.17, note, pos="right")
