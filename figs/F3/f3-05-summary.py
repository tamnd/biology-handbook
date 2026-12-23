"""F3, Chapter 5, fig:summary. The thread of the chapter in one column: a stereocentre makes a molecule chiral, a
chiral molecule has two mirror forms, we name them R and S, and the cell reads one form and not the other."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure

STEPS = [
    "A carbon with four different groups is a stereocentre.",
    "A molecule with one is chiral: it has two mirror forms.",
    "The two forms are enantiomers. We name them R and S.",
    "An enzyme fits one form, so the cell tells left from right.",
]


@figure("f3-05-summary", size=(w(0.95), 3.2),
        alt="Four boxes in a column joined by downward arrows. First, a carbon with four different groups is a"
            " stereocentre. Second, a molecule with one is chiral and has two mirror forms. Third, the two forms are"
            " enantiomers, named R and S. Fourth, an enzyme fits one form, so the cell tells left from right.")
def summary(c):
    y = 2.7
    h = 0.6
    gap = 0.9
    for i, text in enumerate(STEPS):
        yc = y - i * gap
        c.rounded_rect(-2.55, yc - h / 2, 2.55, yc + h / 2, 0.12, fill="light", color="ink", width=1.0)
        c.text((0, yc), text, pos="center", size="footnotesize")
        if i < len(STEPS) - 1:
            c.arrow((0, yc - h / 2), (0, yc - gap + h / 2), color="ink", width=1.1)
