"""F11, Chapter 1, fig:parts-of-an-argument. The bridge of an argument: two facts, a value sentence that nobody said, and
the conclusion on top."""

from _f11_01 import CODE, box, mid, slab, stone, w, words  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure

STONES = [("fact", ("a treatment", "is known", "to work")), ("fact", ("half the", "women do", "not get it")),
          ("missing", ("a trial should", "give each person", "the best", "treatment known"))]
LEGEND = [(0.1, "fact", "a fact"), (1.35, "value", "a value sentence"), (3.35, "missing", "nobody said it")]


@figure("f11-01-parts-of-an-argument", size=(w(1), 2.95), aspect="equal",
        alt="A bridge: three upright stones carry one flat slab. The slab reads: this trial should not give "
            "a placebo. Two are grey: a treatment is known to work; half the women do not get it. The third "
            "is dashed: a trial should give each person the best treatment known.")
def parts_of_an_argument(c):
    for x0, x1 in ((0.0, 0.3), (4.99, 5.29)):
        box(c, x0, 0.8, x1, 2.3, fill=hx("E3D8C6"), color="muted", width=0.8)
    box(c, 0.3, 0.8, 4.99, 0.95, fill=hx("DCE8F0"), color="muted", width=0.8)
    for k, (kind, lines) in enumerate(STONES):
        x0 = 0.42 + 1.52 * k
        stone(c, x0, 0.88, x0 + 1.4, 2.3, kind)
        mid(c, x0 + 0.7, 1.6, lines)
    slab(c, 0.1, 2.3, 5.19, 2.75)
    mid(c, 2.645, 2.525, "this trial should not give a placebo")
    for x, kind, name in LEGEND:
        stone(c, x, 0.2, x + 0.34, 0.46, kind, 0.05)
        words(c, x + 0.4, 0.33, name)
