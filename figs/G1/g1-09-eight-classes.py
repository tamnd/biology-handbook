"""G1, Chapter 9, fig:eight-classes. The eight phenotypic classes of a three-point test cross, as a bar chart, for

the worked illustration of 1000 offspring. The two parental classes are the tallest, the two double-crossover classes
the shortest. Reading the classes from tall to short gives the four frequency tiers the method rests on.
"""

from _g1_09 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


# (label, count, tier)  tier: parental, single, double
CLASSES = [
    ("+\\,+\\,+", 359, "parental"),
    ("a\\,b\\,c", 353, "parental"),
    ("a\\,c", 95, "single"),
    ("b", 93, "single"),
    ("a", 46, "single"),
    ("b\\,c", 42, "single"),
    ("a\\,b", 6, "double"),
    ("c", 6, "double"),
]

SCALE = 1.0 / 160.0      # y units per offspring
BASE = 0.0
FILL = {"parental": tint("accent", 0.55), "single": tint("accent", 0.35), "double": "accent"}


@figure("g1-09-eight-classes", size=(w(1), 3.1), aspect="auto",
        alt="A bar chart of the eight phenotypic classes of a three-point test cross, from a worked total of one"
            " thousand offspring. The horizontal axis lists the eight classes by the mutant traits they carry. Two"
            " tall bars on the left, plus plus plus at 359 and a b c at 353, are labelled parental. Then a c at 95 and"
            " b at 93, then a at 46 and b c at 42, each pair shorter than the last. Two tiny bars on the right, a b at"
            " 6 and c at 6, are labelled double crossover. A note reads parental most common, double crossover"
            " rarest.")
def eight_classes(c):
    dx = 1.18
    x0 = 0.9
    xs = []
    for k, (label, count, tier) in enumerate(CLASSES):
        gap = 0.0
        if k >= 2:
            gap += 0.25
        if k >= 6:
            gap += 0.25
        x = x0 + k * dx + gap
        xs.append(x)
        h = count * SCALE
        bar(c, x, BASE, BASE + h, 0.72, fill=FILL[tier])
        c.text((x, BASE + h), str(count), pos="above", size="footnotesize", color="mutedtext", math=False)
        c.text((x, BASE - 0.08), label, pos="below", size="footnotesize", math=True)
    # baseline
    c.segment((0.3, BASE), (xs[-1] + 0.6, BASE), color="ink", width=1.0)
    # tier labels
    c.text(((xs[0] + xs[1]) / 2, BASE + 359 * SCALE + 0.42), "parental", pos="above", size="footnotesize",
           color="mutedtext")
    c.text(((xs[6] + xs[7]) / 2, BASE + 0.55), "double", pos="above", size="footnotesize", color="accent")
    c.text(((xs[6] + xs[7]) / 2, BASE + 0.32), "crossover", pos="above", size="footnotesize", color="accent")
