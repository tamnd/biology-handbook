"""F1, Chapter 2, fig:powers-line. A ladder of the powers of ten in metres, with prefixes and a few living things set
at their size.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-powers-line", size=(w(0.95), 3.5), aspect="equal",
        alt="A vertical ladder of powers of ten from ten to the minus nine metres at the bottom to ten to the"
            " ninth at the top, each rung a power of ten. Marks on it: a protein at about ten to the minus eight"
            " metres, a bacterium near ten to the minus six, a human cell near ten to the minus five, an ant"
            " near ten to the minus three, a person near ten to the zeroth, a whale between ten to the first and"
            " ten to the second, and a forest near ten to the third. The prefixes nano, micro, milli, kilo, mega"
            " and giga are named beside their powers.")
def powers_line(c):
    step = 0.165               # inches for one power of ten
    c.segment((0, -9.6 * step), (0, 9.6 * step), width=1.0, arrow="<->")
    for n in range(-9, 10):
        c.tick((0, n * step), (1, 0), length=6 if n % 3 == 0 else 3)
    ticks = [(-9, "nano"), (-6, "micro"), (-3, "milli"), (0, ""), (3, "kilo"), (6, "mega"), (9, "giga")]
    for n, prefix in ticks:
        c.text((-0.08, n * step), f"$10^{{{n}}}\\,\\text{{m}}$", pos="left", size="footnotesize")
        if prefix:
            c.text((-0.8, n * step), prefix, pos="left", size="footnotesize", color="mutedtext")
    marks = [(-8, "protein"), (-6, "bacterium"), (-5, "human cell"), (-3, "ant"), (0, "person"), (1.5, "whale"),
             (3, "forest")]
    for n, name in marks:
        c.point((0, n * step), color="accent", r=2.4)
        c.text((0.12, n * step), name, pos="right", size="footnotesize", color="accent")
