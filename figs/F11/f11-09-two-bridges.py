"""F11, Chapter 9, fig:f11-09-two-bridges. Two arguments with the same facts, another value and another end."""

from _f11_09 import CODE, inch, mid, slab, stone, w  # noqa: F401
from bhb.figlib import figure

FACTS = (("eating it:", "no harm", "found"), ("children", "lack", "vitamin A"))
SIDES = [(0.0, ("the maker", "must prove", "it safe"), "wait"), (2.79, ("a deadly", "delay needs", "a reason"), "plant it")]
WIDE = 2.5


@figure("f11-09-two-bridges", size=(w(1), 1.5), aspect="equal",
        alt="Two small bridges stand side by side. Each has the same two grey stones: eating it, no harm found; children lack "
            "vitamin A. The left bridge has a stone with a double outline: the maker must prove it safe. Its slab on top "
            "reads: wait. The right bridge has a stone with a double outline: a deadly delay needs a reason. Its slab on top "
            "reads: plant it.")
def two_bridges(c):
    inch(c)
    for x, value, end in SIDES:
        slab(c, x, 0.8, x + WIDE, 1.15)
        mid(c, x + WIDE / 2, 0.975, end)
        for (a, b), kind, lines in zip(((0.05, 0.72), (0.8, 1.47), (1.55, 2.45)), ("fact", "fact", "value"),
                                       (*FACTS, value)):
            stone(c, x + a, 0.0, x + b, 0.8, kind)
            mid(c, x + (a + b) / 2, 0.4, lines)
    c.segment((0, 0), (5.29, 0), color="ink", width=1.2)
