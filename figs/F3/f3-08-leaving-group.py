"""F3, Chapter 8, fig:leaving-group. Good leaving groups are weak bases; poor ones are strong bases."""

from _f3_08 import CODE, cross_mark, tick_mark, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns under a single rule, good leaving groups on the left and poor leaving groups on the right. On the"
       " left, three entries, each a formula with a tick: iodide I minus, labelled a very weak base; a phosphate group"
       " O P O three, labelled charge spread by resonance; and a neutral thioether, the leaving group of SAM, labelled"
       " leaves without a charge. On the right, two entries, each a formula with a cross: hydroxide O H minus, labelled"
       " a strong base; and amide N H two minus, labelled a strong base. A heading over the two columns reads the"
       " weaker the base, the better it leaves. A note under the right column reads these leave only after they are"
       " changed into something weaker.")

GOOD = [
    (r"\mathrm{I^-}", "a very weak base"),
    (r"\mathrm{{-}OPO_3}", "charge spread by resonance"),
    (r"\mathrm{R{-}S{-}R'}", "leaves without a charge"),
]
POOR = [
    (r"\mathrm{OH^-}", "a strong base"),
    (r"\mathrm{NH_2^-}", "a strong base"),
]


@figure("f3-08-leaving-group", size=(w(0.98), 3.05), aspect="auto", alt=ALT)
def leaving_group(c):
    c.text((4.0, 2.95), "the weaker the base, the better it leaves", pos="center", size="footnotesize", color="ink")
    c.segment((0.5, 2.68), (7.5, 2.68), color="light", width=0.9)
    c.segment((4.0, 0.3), (4.0, 2.6), color="light", width=0.7)

    c.text((2.0, 2.45), "good leaving groups", pos="center", size="footnotesize", color="accent")
    for i, (formula, note) in enumerate(GOOD):
        y = 2.0 - 0.62 * i
        tick_mark(c, 0.7, y)
        c.label((1.0, y), formula, pos="right", size="footnotesize", color="ink")
        c.text((2.5, y - 0.22), note, pos="center", size="scriptsize", color="mutedtext")

    c.text((5.9, 2.45), "poor leaving groups", pos="center", size="footnotesize", color="mutedtext")
    for i, (formula, note) in enumerate(POOR):
        y = 2.0 - 0.62 * i
        cross_mark(c, 4.7, y)
        c.label((5.0, y), formula, pos="right", size="footnotesize", color="ink")
        c.text((6.3, y - 0.22), note, pos="center", size="scriptsize", color="mutedtext")
    c.text((5.9, 0.4), "changed to something weaker first", pos="center", size="scriptsize", color="mutedtext")
