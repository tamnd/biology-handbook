"""F7, Chapter 16, fig:f7-16-melk-colonies. The soft-agar test of the MELK paper, redrawn: the gene gave no more colonies than the empty control, while a known cancer gene gave many.

Redrawn from Giuliano and co-workers 2018 (eLife 7:e32838), figure 1, under CC BY 4.0."""

from _f7_16 import CODE, dish, head, inch, say  # noqa: F401
from bhb.figlib import figure

# (label, number of colony dots, note)
WELLS = [
    ("empty control", 6, "must say no"),
    ("known cancer gene", 60, "must say yes"),
    ("a weaker gene", 20, "must say yes"),
    ("MELK added", 7, "the test"),
]


@figure(
    "f7-16-melk-colonies",
    size=(5.3, 2.95),
    alt=(
        "Four round wells of soft agar seen from above, each with colonies as small dots. The empty control well "
        "has few colonies. The well with a known cancer gene has many. A well with a weaker gene has some. The well "
        "with MELK added has about as few as the empty control. So adding MELK did not raise the number of "
        "colonies. Redrawn from Giuliano and co-workers 2018 under the Creative Commons Attribution licence."
    ))
def melk_colonies(c):
    inch(c)
    r = 0.52
    for i, (lab, n, note) in enumerate(WELLS):
        x = 0.75 + i * 1.22
        dish(c, x, 1.55, r, n, seed=i + 3, big=1.0 if i in (1, 2) else 0.0)
        head(c, x, 2.72, lab)
        say(c, x, 2.46, note, size="footnotesize")
        say(c, x, 0.82, f"{n} colonies", size="footnotesize")
    say(c, 2.6, 0.48, "Adding MELK gave no more colonies than the empty control.", pos="below")
    say(c, 2.6, 0.2, r"\textit{Redrawn from Giuliano and co-workers 2018, eLife, CC BY 4.0. Counts are drawings.}", pos="below", size="footnotesize")
