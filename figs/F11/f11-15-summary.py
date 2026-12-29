"""F11, Chapter 15, fig:summary. The six steps of the chapter, and the free chair of the first page."""

import _f11_table as t
from _f11_15 import CODE, box, door, heads, mid, phone, range_mark, shield, two_bubbles, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    (lambda c, x, y: phone(c, x, y, 0.33), ("a worry",), ("what did I see,", "what did I add?"), ("Wuhan,", "30 December 2019")),
    (lambda c, x, y: door(c, x, y - 0.17, 0.34), ("the door",), ("who can act on it?",), ("a survey, a hospital",)),
    (lambda c, x, y: shield(c, x, y, 0.34), ("the price",), ("who was counted?",), ("47 of 68", "had a bad effect")),
    (lambda c, x, y: range_mark(c, x, y, 0.22), ("a doubt",), ("known, not known,", "what next, when?"),
     ("beef in Britain,", "SARS in Ha Noi")),
    (lambda c, x, y: two_bubbles(c, x, y - 0.04, 0.8), ("trust",), ("what were the words", "of the question?"),
     ("two wordings,", "two orders")),
    (lambda c, x, y: heads(c, x, y - 0.02, 5, 0.105), ("a decision",), ("which reasons,", "which changes?"), ("Lamps by the marsh",)),
]
X = (0.72, 1.62, 3.05)
STEP, RIGHT = 0.42, 4.42


@figure("f11-15-summary", size=(w(1), 2.95), aspect="equal",
        alt="A table of six rows: the step, its question, the case. A worry: what did I see, what did I "
            "add? Wuhan. The door: who can act on it? The price: who was counted? 47 of 68 had a bad "
            "effect. A doubt: known, not known, what next, when? Beef in Britain, SARS in Ha Noi. Trust: "
            "what were the words of the question? A decision: which reasons, which changes? Lamps by the "
            "marsh. On the right one free chair: your place.")
def summary(c):
    top = 6 * STEP
    box(c, 0.02, top, RIGHT, top + 0.3, fill=tint("ink", 0.9))
    for x, head in zip(X, ("the step", "the question", "the case")):
        words(c, x, top + 0.15, head)
    for k, (icon, *cells) in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0.02, y - STEP / 2, RIGHT, y + STEP / 2, color="muted", width=0.7)
        icon(c, 0.36, y)
        for x, lines in zip(X, cells):
            words(c, x, y + 0.083 * (len(lines) - 1), lines)
    t.empty_chair(c, 4.87, 0.85, 1.05)
    mid(c, 4.87, 0.62, ("your", "place"))
