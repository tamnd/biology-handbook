"""F3, Chapter 5, fig:f3-05-summary. From a carbon with four different groups to an enzyme that fits one form."""

from _f3_05 import mirror
from _f3_kit import CODE, card, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-summary", size=(5.02, 2.6),
        alt="Four boxes in a column joined by downward arrows. First, a carbon with four different groups is a"
            " stereocentre. Second, a molecule with one is chiral and has two mirror forms. Third, the two forms"
            " are enantiomers, named R and S. Fourth, an enzyme fits one form, so the cell tells left from right.")
def summary(c):
    inch(c)
    rows = ("a carbon with four different groups is a stereocentre", "a molecule with one is chiral: it has two mirror forms",
            "the two forms are enantiomers, named R and S", "an enzyme fits one form, so the cell tells left from right")
    for i, words in enumerate(rows):
        y = -0.6 * i
        card(c, 0, y - 0.18, 4.2, y + 0.18, color="accent" if i == 3 else "muted")
        c.text((2.1, y), words, pos="center")
        if i:
            c.arrow((2.1, y + 0.4), (2.1, y + 0.2), width=1.0)
