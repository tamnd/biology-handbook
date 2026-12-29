"""F5, Chapter 7, fig:f5-07-two-loops. The loop of the milk-sugar genes with two minuses, and a repressor that blocks
its own gene with one. The arrows of loop (a) after Novick and Weiner and Ozbudak and co-workers [novick1957,
ozbudak2004].
"""

from _f5_07 import CODE, box, influence, lines, w  # noqa: F401
from bhb.figlib import figure


@figure("f5-07-two-loops", size=(w(1), 2.5), aspect="equal",
        alt="Two loops of rounded boxes joined by dashed arrows with signs. Loop a: permease to inducer inside, plus;"
            " inducer inside to active repressor, minus; active repressor to permease, minus. It is marked two"
            " minuses, positive. Loop b: gene at work to repressor, plus; repressor to gene at work, minus. It is"
            " marked one minus, negative.")
def two_loops(c):
    W = w(1)
    c.view(0, W, 0, 2.5)
    c.text((0.02, 2.37), "\\strut (a) the milk-sugar genes", pos="right", gap=0)
    box(c, 1.55, 1.92, 1.0, 0.32, ("permease",))
    box(c, 2.55, 0.4, 0.95, 0.46, ("inducer", "inside"))
    box(c, 0.56, 0.4, 1.04, 0.46, ("active", "repressor"))
    influence(c, (1.86, 1.72), (2.47, 0.67), "+", (0.16, 0.06))
    influence(c, (2.04, 0.4), (1.12, 0.4), "-", (0, -0.13))
    influence(c, (0.62, 0.67), (1.23, 1.72), "-", (-0.16, 0.06))
    lines(c, 1.55, 0.98, ("two minuses:", "positive"), color="accent")
    x = 4.22
    c.text((x - 1.0, 2.37), "\\strut (b) a gene that holds a level", pos="right", gap=0)
    box(c, x, 1.92, 1.9, 0.32, ("its own gene at work",))
    box(c, x, 0.4, 1.9, 0.32, ("repressor protein",))
    influence(c, (x + 0.72, 1.74), (x + 0.72, 0.58), "+", (0.14, 0))
    influence(c, (x - 0.72, 0.58), (x - 0.72, 1.74), "-", (-0.14, 0))
    lines(c, x, 1.16, ("one minus:", "negative"), color="accent")
