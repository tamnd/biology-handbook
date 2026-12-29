"""F11, Chapter 8, fig:two-reasons. Singer and Regan: two arguments with other stones under slabs that look alike
[@gruen2024; @singer1975; @regan1983]."""

from _f11_08 import CODE, inch, mid, slab, stone, w  # noqa: F401
from bhb.figlib import figure

SIDES = [
    (0.0, "Peter Singer, 1975", ("animals", "can suffer"), ("equal suffering", "counts equally,", "whoever suffers"),
     ("cause no suffering, unless", "the good is greater for all"), ("may allow", "a rare case")),
    (2.72, "Tom Regan, 1983", ("a mouse lives", "a life that", "matters to it"),
     ("whoever lives such", "a life may not be", "used as a tool"), ("do not use", "animals at all"),
     ("allows no case, however", "great the good")),
]
WIDE = 2.57


@figure("f11-08-two-reasons", size=(w(1), 2.55), aspect="equal",
        alt="Two arguments side by side, each built of stones. On the left Peter Singer, 1975. A grey stone: animals "
            "can suffer. A stone with a double outline: equal suffering counts equally, whoever suffers. The slab on "
            "both: cause no suffering, unless the good is greater for all. Below: may allow a rare case. On the right Tom "
            "Regan, 1983. A grey stone: a mouse lives a life that matters to it. A stone with a double outline: "
            "whoever lives such a life may not be used as a tool. The slab on both: do not use animals at all. Below: "
            "allows no case, however great the good.")
def two_reasons(c):
    inch(c)
    for x, name, fact, value, end, below in SIDES:
        mid(c, x + WIDE / 2, 2.45, name)
        slab(c, x, 1.75, x + WIDE, 2.2)
        mid(c, x + WIDE / 2, 1.975, end)
        stone(c, x + 0.04, 0.85, x + 1.1, 1.75, "fact")
        mid(c, x + 0.57, 1.3, fact)
        stone(c, x + 1.17, 0.85, x + WIDE - 0.04, 1.75, "value")
        mid(c, x + (1.17 + WIDE - 0.04) / 2, 1.3, value)
        c.arrow((x + WIDE / 2, 0.8), (x + WIDE / 2, 0.52), color="ink", width=1.1)
        mid(c, x + WIDE / 2, 0.3, below)
