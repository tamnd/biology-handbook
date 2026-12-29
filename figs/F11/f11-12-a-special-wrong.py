"""F11, Chapter 12, fig:a-special-wrong. Three facts and one value sentence carry the ban."""

from _f11_12 import CODE, mid, slab, stone, w, words  # noqa: F401
from bhb.figlib import figure

STONES = [(0.05, 1.2, "fact", ("it cannot tell", "a soldier", "from a child")),
          (1.32, 1.2, "fact", ("it turns", "the art of", "healing round")),
          (2.59, 1.2, "fact", ("it can cross", "a border and", "come back")),
          (3.86, 1.38, "value", ("people who take", "no part in a war", "may not be", "made its target"))]


@figure("f11-12-a-special-wrong", size=(w(1), 2.45), aspect="equal",
        alt="An argument built of stones. Three grey stones stand below: it cannot tell a soldier from a "
            "child; it turns the art of healing round; it can cross a border and come back. Beside them "
            "stands a stone with a double outline: people who take no part in a war may not be made its "
            "target. A slab lies on top of all four: no state may have such a weapon.")
def a_special_wrong(c):
    for x, wide, kind, lines in STONES:
        stone(c, x, 0.62, x + wide, 1.92, kind)
        mid(c, x + wide / 2, 1.27, lines)
    slab(c, 0.0, 1.92, 5.29, 2.38)
    mid(c, 2.645, 2.15, "no state may have such a weapon")
    c.segment((0.0, 0.6), (5.29, 0.6), color="muted", width=1.2)
    stone(c, 0.5, 0.12, 0.84, 0.38, "fact", 0.05)
    words(c, 0.9, 0.25, "a fact")
    stone(c, 2.6, 0.12, 2.94, 0.38, "value", 0.05)
    words(c, 3.0, 0.25, "a value sentence")
