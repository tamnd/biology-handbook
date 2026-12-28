"""G1, Chapter 11, fig:point-mutation. A point mutation in close-up: the usual allele, a forward mutation that
changes one letter to make a new allele, and a reverse mutation that changes it back. The letters are illustrative.
"""

from _g1_11 import CODE, dna_row, w  # noqa: F401
from bhb.figlib import figure


X0 = 3.2


@figure("g1-11-point-mutation", size=(w(0.95), 3.0), aspect="equal",
        alt="A short stretch of DNA drawn as a ladder with its letters, in three rows. The top row, labelled"
            " the usual allele, reads the sequence A C G T A C. The middle row, labelled forward mutation, shows"
            " an arrow pointing to the fourth letter, where the T has changed to a G, so the row now reads A C G"
            " G A C, with the changed letter in the accent colour. The bottom row, labelled a reverse mutation,"
            " shows an arrow pointing back to that same place, where the G has changed back to T, returning the"
            " sequence to A C G T A C. The first arrow is labelled to the new allele, the second back again.")
def point_mutation(c):
    top, mid, bot = 2.7, 1.5, 0.3
    dna_row(c, X0, top, ["A", "C", "G", "T", "A", "C"])
    dna_row(c, X0, mid, ["A", "C", "G", "G", "A", "C"], changed=3)
    dna_row(c, X0, bot, ["A", "C", "G", "T", "A", "C"])

    c.text((X0 - 0.3, top), "usual allele", pos="left", size="footnotesize", color="mutedtext")
    c.text((X0 - 0.3, mid), "forward mutation", pos="left", size="footnotesize", color="mutedtext")
    c.text((X0 - 0.3, bot), "reverse mutation", pos="left", size="footnotesize", color="mutedtext")
    xr = X0 + 3 * 0.5
    c.arrow((xr, top - 0.4), (xr, mid + 0.4), color="accent", width=1.0)
    c.arrow((xr, mid - 0.4), (xr, bot + 0.4), color="ink", width=1.0)
    c.text((xr + 0.15, (top + mid) / 2), "to the new allele", pos="right", size="footnotesize", color="accent")
    c.text((xr + 0.15, (mid + bot) / 2), "back again", pos="right", size="footnotesize", color="mutedtext")
