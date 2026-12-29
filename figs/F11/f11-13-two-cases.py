"""F11, Chapter 13, fig:two-cases. The two arguments of the debate as two bridges."""

from _f11_13 import CODE, mid, slab, stone, w, words  # noqa: F401
from bhb.figlib import figure

CASES = [
    (0.02, ("the work", "should go on"),
     (("fact", ("new illnesses", "come from", "nature")), ("fact", ("the work", "can show", "what to watch")),
      ("value", ("we should", "learn before", "harm comes")))),
    (2.73, ("wait and", "compare first"),
     (("fact", ("accidents", "have", "happened")), ("fact", ("safer ways", "may teach", "the same")),
      ("value", ("nobody", "should carry a", "risk unasked")))),
]


@figure("f11-13-two-cases", size=(w(1), 2.1), aspect="equal",
        alt="Two bridges side by side, each a slab on three stones. Left, the slab reads: the work should go on. Two "
            "grey stones read: new illnesses come from nature; the work can show what to watch. A stone with a double "
            "outline reads: we should learn before harm comes. Right, the slab reads: wait and compare first. Two grey "
            "stones read: accidents have happened; safer ways may teach the same. A stone with a double outline reads: "
            "nobody should carry a risk unasked. A legend below shows a grey stone for a claim about facts and a stone "
            "with a double outline for a value.")
def two_cases(c):
    for x0, end, stones in CASES:
        widths = (0.78, 0.81, 0.90)
        x = x0
        for (kind, lines), ww in zip(stones, widths):
            stone(c, x, 0.72, x + ww, 1.4, kind)
            mid(c, x + ww / 2, 1.06, lines)
            x += ww + 0.025
        slab(c, x0, 1.4, x0 + 2.54, 1.86)
        mid(c, x0 + 1.27, 1.63, end)
    c.segment((0.02, 0.72), (2.56, 0.72), color="ink", width=1.4)
    c.segment((2.73, 0.72), (5.27, 0.72), color="ink", width=1.4)
    stone(c, 0.55, 0.2, 0.87, 0.42, "fact", 0.05)
    words(c, 0.93, 0.31, "a claim about facts")
    stone(c, 3.05, 0.2, 3.37, 0.42, "value", 0.05)
    words(c, 3.43, 0.31, "a value")
