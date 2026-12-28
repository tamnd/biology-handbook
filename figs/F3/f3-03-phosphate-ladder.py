"""F3, Chapter 3, fig:f3-03-phosphate-ladder. AMP, ADP and ATP: adenine and ribose with one, two and three phosphate
groups."""

from _f3_03 import PO
from _f3_kit import CODE, adenosine, f, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-phosphate-ladder",
    size=(5.29, 2.4),
    alt="Three line structures in a row, each the same adenine base and ribose sugar with a different number"
    " of phosphate groups, all phosphates lit on orange patches. AMP, on the left, has one phosphate,"
    " labelled one phosphate. ADP, in the middle, has a chain of two phosphates, labelled two phosphates."
    " ATP, on the right, has a chain of three phosphates, labelled three phosphates. A note says each"
    " extra phosphate stores more of the energy the cell spends.")
def phosphate_ladder(c):
    inch(c)
    for x, n, name, note in (
        (0.72, 1, "AMP", "one phosphate"),
        (2.47, 2, "ADP", "two phosphates"),
        (4.565, 3, "ATP", "three phosphates"),
    ):
        m = adenosine(c, (x, 0), n, b=0.2, extra=f"O{'ABG'[n - 1]}3:O- P{'ABG'[n - 1]} 180 - 1.25")
        m.patch(" ".join(f"P{k} O{k}1 O{k}2 O{k}3" for k in "ABG"[:n]), PO, r=0.1)
        lines(c, (x, -0.95), f"{name}|{note}", pos="below", gap=0)
    lines(
        c,
        (2.6, -1.4),
        "each extra phosphate stores more of the energy the cell spends",
        pos="below",
        gap=0,
        color="muted",
    )
