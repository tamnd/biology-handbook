"""F3, Chapter 5, fig:medicines-chiral. The number of stereocentres in ten common medicines, counted from the
standard structure of each. Many everyday drugs carry one or more stereocentres, so they come in more than one hand.
The counts are read off the structures, not measured."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure

DRUGS = [
    ("morphine", 5),
    ("penicillin G", 3),
    ("menthol", 3),
    ("thalidomide", 1),
    ("adrenaline", 1),
    ("naproxen", 1),
    ("ibuprofen", 1),
    ("caffeine", 0),
    ("aspirin", 0),
    ("paracetamol", 0),
]

UNIT = 0.62          # canvas units per stereocentre
DY = 0.32


@figure("f3-05-medicines-chiral", size=(w(0.95), 3.4),
        alt="A horizontal bar chart of the number of stereocentres in ten medicines, counted from the standard"
            " structure. Morphine has five, penicillin G three, menthol three, thalidomide one, adrenaline one,"
            " naproxen one, ibuprofen one, and caffeine, aspirin and paracetamol zero each. The bars run from a"
            " baseline marked zero to five stereocentres.")
def medicines_chiral(c):
    y0 = -0.1
    for i, (name, n) in enumerate(DRUGS):
        y = (len(DRUGS) - 1 - i) * DY
        c.text((-0.12, y), name, pos="left", size="footnotesize")
        if n > 0:
            c.polygon([(0, y - 0.11), (n * UNIT, y - 0.11), (n * UNIT, y + 0.11), (0, y + 0.11)],
                      fill="series1", color="series1", width=0.5)
        c.text((n * UNIT + 0.14, y), str(n), pos="right", size="footnotesize")
    # the baseline and ticks
    top = (len(DRUGS) - 1) * DY + 0.2
    c.segment((0, y0), (0, top), color="ink", width=1.0)
    for k in range(0, 6):
        c.segment((k * UNIT, y0), (k * UNIT, y0 - 0.06), color="ink", width=0.9)
        c.text((k * UNIT, y0 - 0.12), str(k), pos="below", size="footnotesize")
    c.text((2.5 * UNIT, y0 - 0.5), "stereocentres", pos="below", size="footnotesize")
