"""F3, Chapter 1, fig:isomers. Two molecules with the same formula: butane and isobutane, both C4H10.

Butane is a straight chain; isobutane is branched. Below, a small table of how many carbon skeletons each small
formula allows.
"""

from _f3_01 import CODE, chain, w, zigzag  # noqa: F401
from bhb.figlib import figure

COUNTS = [("4", "2"), ("5", "3"), ("6", "5"), ("7", "9")]


@figure("f3-01-isomers", size=(w(1), 2.9),
        alt="At the top, two skeletal molecules side by side, both labelled C4H10. On the left, butane, a straight"
            " zigzag of four carbon atoms, boiling at minus 1 degree. On the right, isobutane, a central carbon"
            " with three branches, boiling at minus 12 degrees. Below is a small table: four carbon atoms give two"
            " skeletons, five give three, six give five, seven give nine.")
def isomers(c):
    # butane, a straight chain of four
    pts = zigzag(-2.6, 1.3, 4, step=0.5, rise=0.34)
    chain(c, pts)
    c.text((-2.6, 0.5), r"butane", pos="center", size="footnotesize")
    c.text((-2.6, 0.15), r"\mathrm{C_4H_{10}},\ -1\,°\mathrm{C}", pos="center", size="footnotesize", math=True)

    # isobutane, a central carbon with three branches
    cx, cy = 2.4, 1.35
    c.segment((cx, cy), (cx, cy + 0.5))
    c.segment((cx, cy), (cx - 0.5, cy - 0.34))
    c.segment((cx, cy), (cx + 0.5, cy - 0.34))
    c.text((cx, 0.5), r"isobutane", pos="center", size="footnotesize")
    c.text((cx, 0.15), r"\mathrm{C_4H_{10}},\ -12\,°\mathrm{C}", pos="center", size="footnotesize", math=True)

    # the count table, below a dividing line
    c.segment((-3.4, -0.2), (3.4, -0.2), color="muted", width=0.7)
    c.text((-3.2, -0.6), "carbon atoms", pos="left", size="footnotesize")
    c.text((-3.2, -1.05), "skeletons", pos="left", size="footnotesize")
    for i, (n, s) in enumerate(COUNTS):
        x = 0.4 + i * 0.9
        c.text((x, -0.6), n, pos="center", size="footnotesize")
        c.text((x, -1.05), s, pos="center", size="footnotesize")
