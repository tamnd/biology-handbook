"""F7, Chapter 7, fig:f7-07-two-pictures. One claim and two gels: the first supports it, and the second does not."""

from _f7_07 import CODE, RULER, inch, say, strains, way  # noqa: F401
from bhb.figlib import figure

FIRST = [RULER, [], [(3100, 0.95)], [(1900, 0.9)], [(1900, 0.85)], [(1900, 0.95)], [(1900, 0.8)]]
SECOND = [RULER, [], [(3100, 0.9)], [(1900, 0.95)], [(1900, 0.85)], [(3100, 0.35), (1900, 0.8)], []]


@figure(
    "f7-07-two-pictures",
    size=(5.15, 2.75),
    alt=(
        "Two dark gels side by side with the lanes L, 0, 1, 2, A, B and C. Panel a: the blank 0 is empty, control 1 has "
        "one band of about 3,000 base pairs, and control 2 and the strains A, B and C have one band of about 1,900. "
        "Panel b: the first four lanes and strain A look the same, strain B has a band at 1,900 and a weaker one "
        "at 3,100, and strain C has no band at all."
    ))
def pictures(c):
    inch(c)
    top, low, wide = 0.0, -2.1, 0.33
    for x0, seen, name, seed in ((0.0, FIRST, "(a)", 3), (2.6, SECOND, "(b)", 8)):
        y = strains(c, x0, top, low, seen, wide, seed, 0.27)
        for k, lane in enumerate(("L", "0", "1", "2", "A", "B", "C")):
            say(c, x0 + wide * (k + 0.5), top + 0.13, lane)
        say(c, x0 + wide * 3.5, low - 0.17, name)
        if not x0:
            for pairs, words in ((3000, "3,000"), (2000, "2,000"), (500, "500")):
                c.text((x0 - 0.04, y(way(pairs) * 0.988)), words, pos="left")
