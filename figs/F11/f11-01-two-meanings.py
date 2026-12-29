"""F11, Chapter 1, fig:two-meanings. One phrase, standard of care, with two meanings and two answers."""

from _f11_01 import CODE, bubble, cross, globe, house, mid, stone, w, words  # noqa: F401
from bhb.figlib import figure

SIDES = [
    (0.02, ("the best that is", "known anywhere"), ("in 1997:", "the long treatment"),
     ("so the placebo is", "less than the standard")),
    (2.74, ("what people get", "at this place"), ("in 1997:", "no treatment"),
     ("so the placebo is", "no less than the standard")),
]


@figure("f11-01-two-meanings", size=(w(1), 3.35), aspect="equal",
        alt="Two arrows lead from the words standard of care to two boxes. The left box has a globe and "
            "reads: the best that is known anywhere; in 1997: the long treatment; so the placebo is less "
            "than the standard. The right box has a house with a cross and reads: what people get at this "
            "place; in 1997: no treatment; so the placebo is no less than the standard.")
def two_meanings(c):
    bubble(c, 1.75, 2.92, 3.54, 3.25, tail=0.13)
    mid(c, 2.645, 3.085, "standard of care")
    for k, (x0, meaning, year, so) in enumerate(SIDES):
        x1, m = x0 + 2.53, x0 + 1.265
        c.segment((2.25 + 0.79 * k, 2.92), (m, 2.5), color="ink", width=1.4, arrow="->")
        stone(c, x0, 0.42, x1, 2.46, "value")
        (globe if k == 0 else (lambda c, x, y: (house(c, x, y - 0.16, 0.34, None), cross(c, x, y - 0.04, 0.05))))(
            c, x0 + 0.38, 2.1)
        words(c, x0 + 0.72, 2.18, meaning)
        c.segment((x0 + 0.15, 1.78), (x1 - 0.15, 1.78), color="muted", width=0.7)
        mid(c, m, 1.47, year)
        c.segment((x0 + 0.15, 1.16), (x1 - 0.15, 1.16), color="muted", width=0.7)
        mid(c, m, 0.82, so)
    mid(c, 2.645, 0.17, "the same trial, the same words, two answers")
