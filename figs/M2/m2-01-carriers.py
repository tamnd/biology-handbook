"""M2, Chapter 1, fig:m2-01-carriers. Three carriers, each filled by breaking paths and emptied by building paths."""

from _m2_01 import inch, lines, turn
from _m2_map import coin, hexa, square
from bhb.figlib import figure

COLS = [("a phosphate", lambda c, p: coin(c, p, 3, word="left"), lambda c, p: coin(c, p, 2, word="right")),
        ("two electrons", lambda c, p: square(c, p, True, word="left"), lambda c, p: square(c, p, False, word="right")),
        ("a carbon group", lambda c, p: hexa(c, p, color="accent", name="acetyl{-}CoA", word="left"), lambda c, p: hexa(c, p, word="right"))]


@figure(
    "m2-01-carriers",
    size=(5.29, 2.9),
    alt=(
        "Three rings side by side, each made of two arrows that turn clockwise between a box at the top, paths that break down,"
        " and a box at the foot, paths that build and other work. First ring, a phosphate: ATP goes down on the right, ADP comes"
        " up on the left. Second ring, two electrons: NADH goes down, NAD plus comes up. Third ring, a carbon group: acetyl-CoA"
        " goes down, CoA comes up."
    ))
def carriers(c):
    inch(c)
    for y, w in ((1.12, "paths that break down"), (-1.12, "paths that build, and other work")):
        c.rounded_rect(-0.84, y - 0.15, 4.4, y + 0.15, 0.06, fill="#F4F5F7", color="ink", width=1.0)
        c.text((1.78, y), w)
    for k, (what, full, empty) in enumerate(COLS):
        x = 0.02 + 1.76 * k
        turn(c, x, 0, 0.74, 72, -72, width=1.5, color="accent")
        turn(c, x, 0, 0.74, 252, 108, width=1.1, dash="solid")
        full(c, (x + 0.74, 0))
        empty(c, (x - 0.74, 0))
        lines(c, (x, 0.42), what)
