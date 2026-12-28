"""F3, Chapter 7, fig:f3-07-formal-charge. The sum of the charges is the same before and after a proton joins an
amine."""

from _f3_07 import amine, ammonium
from _f3_kit import CODE, go, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-formal-charge",
    size=(5.29, 2.2),
    alt="A proton transfer drawn with charge bookkeeping. On the left, an amine nitrogen with a lone pair,"
    " neutral, sits beside a proton written H plus. A curved arrow runs from the lone pair to the proton."
    " Below the left side a sum reads total charge zero plus one equals plus one. On the right, after the"
    " arrow, the nitrogen now carries the new hydrogen and a plus charge, written N H plus, and there is"
    " no separate proton. Below the right side a sum reads total charge plus one. A note reads the atom"
    " the pair leaves gains a plus; the atom it joins loses a plus. The total is the same on both sides.")
def formal_charge(c):
    inch(c)
    amine(c, (0.65, 0.1), "R")
    go(c, 1.95, 2.75, 0.1)
    ammonium(c, (3.6, 0.1), "R")
    c.label((0.95, -0.55), r"0 + 1 = +1", pos="center", color="accent")
    c.label((3.6, -0.55), r"+1", pos="center", color="accent")
    c.text((2.2, -0.55), "total charge", pos="center", color="accent")
    lines(
        c,
        (2.2, -0.78),
        "the nitrogen gives its pair and gains a plus;|the proton takes the pair and loses its plus",
        pos="below",
        gap=0,
        color="muted",
    )
