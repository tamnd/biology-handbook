"""E1, Chapter 4, fig:e1-04-jackpot-strip (02-two-predictions.md). One mutation in the second of four rounds of
division, and the family that it leaves. The panels match the steps of mech:e1-04-jackpot. Our own drawing."""

from _e1_04 import CODE, sheet, tree, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-04-jackpot


@figure("e1-04-jackpot-strip", size=(w(1), 1.75), panels=4, cols=4,
        alt="Four panels of a family tree of cells that grows downwards. Panel 1, one sensitive cell: a single open"
            " circle at the top. Panel 2, one error: two rounds of division give four cells, and one of the four is a"
            " filled circle in the accent colour. Panel 3, the family doubles: a third round gives eight cells, of"
            " which two neighbours are filled. Panel 4, the count: a fourth round gives sixteen cells, of which four"
            " neighbours are filled, and the open cells are drawn in a light colour.")
def jackpot_strip(p1, p2, p3, p4):
    for p, shown, cap in ((p1, 0, "one sensitive cell"), (p2, 2, "one error"), (p3, 3, "the family doubles"),
                          (p4, 4, "the count")):
        sheet(p, 3.2, 3.3)
        tree(p, 0.05, 3.15, 3.1, 0.2, 4, born=(2, 1), shown=shown, r=0.072, dead=shown == 4)
        p.caption = cap
