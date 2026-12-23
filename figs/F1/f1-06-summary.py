"""F1, Chapter 6, fig:summary. The chapter in one picture: a crowd of macromolecules, with the four numbers that

describe it, and the chain that links a concentration to a count to a spacing.
"""

from _f1_06 import CODE, blob, crowd, rna, ribosome, w  # noqa: F401
from bhb.figlib import figure

R = 0.58


@figure("f1-06-summary", size=(w(0.75), 3.0), aspect="auto",
        alt="A single square drawn as the inside of a cell, packed about a quarter full with protein shapes,"
            " ribosomes and a strand of nucleic acid, with thin channels of water between. Four labels point into the"
            " picture: the macromolecules are at 300 to 400 grams per litre; they fill about a quarter of the volume;"
            " the spacing from one protein to the next is about six nanometres; and about six thousand water molecules"
            " surround each protein. A short arrow chain along the bottom reads concentration, then count, then"
            " spacing.")
def summary(c):
    c.rounded_rect(0.4, 2.4, 9.6, 11.4, 0.4, color="ink", width=1.2, fill="white")
    crowd(c, 1.0, 3.0, 9.0, 10.8, step=1.6, r=R, seed=5.0)
    ribosome(c, 2.6, 9.4, 0.95)
    ribosome(c, 7.4, 4.2, 0.95)
    rna(c, 3.2, 7.0, 3.2)

    labels = [
        ((10.0, 10.4), "300 to 400 g/L"),
        ((10.0, 8.4), "a quarter full"),
        ((10.0, 6.4), "6 nm apart"),
        ((10.0, 4.4), "about 6000 water each"),
    ]
    for (x, y), t in labels:
        c.text((x, y), t, pos="right", size="footnotesize")

    # the chain along the bottom
    y = 1.1
    stops = [(1.4, "concentration"), (5.0, "count"), (8.4, "spacing")]
    for x, t in stops:
        c.text((x, y), t, pos="center", size="footnotesize")
    c.segment((2.8, y), (4.0, y), color="muted", width=1.0, arrow="->")
    c.segment((5.8, y), (7.4, y), color="muted", width=1.0, arrow="->")
