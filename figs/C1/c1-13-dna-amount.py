"""C1, Chapter 13, fig:dna-amount. The amount of DNA in one cell over two cycles. It is flat at one set through G1,
doubles through S, holds at two sets through G2 and M, and halves back to one set at division. The HeLa phase times
(milo2015) set the width of each phase. A plot of our own; the shape is the teaching point, not a measured trace."""

from _c1_kit import plot_in
from bhb.figlib import figure, physics as ph, tint
from _c1_13 import FOLLOW, TOTAL


CODE = "C1"


@figure("c1-13-dna-amount", size=(4.28, 2.5), alt="A line showing the DNA in one cell over two cell cycles. Time runs along the bottom, DNA per cell up the "
            "side with marks at one set and two sets. The line is flat at one set through G1, rises as a slope through "
            "S to two sets, stays flat at two sets through G2 and M, then drops straight back to one set at division. "
            "The same shape repeats for a second cycle. G1, S, G2 and M are marked along the bottom.")
def dna_amount(c):
    f = plot_in(c, 4.28, 2.5, (0, 48), (0, 2.5), x="time (h)", y="DNA per cell (sets)", left=0.3, foot=0.44,
                xticks=[], yticks=[1, 2])
    for k in range(2):
        t = 24 * k
        c.polygon([f(t + 23, 0), f(t + 24, 0), f(t + 24, 2.2), f(t + 23, 2.2)], fill=tint(FOLLOW, 0.75), color=None)
        for u in (11, 19, 23, 24):
            c.segment(f(t + u, 0), f(t + u, 2.2), color="light", width=0.7)
        for u, name in ((5.5, "G1"), (15, "S"), (21, "G2")):
            c.text(f(t + u, 0.2), name, pos="center", color="muted")
        c.text(f(t + 23.5, 2.2), "M", pos="above", color="muted", gap=2)
    c.path([f(*p) for p in ((0, 1), (11, 1), (19, 2), (24, 2), (24, 1), (35, 1), (43, 2), (48, 2), (48, 1))],
           color=FOLLOW, width=1.8)
    for t in (0, 24, 48):
        c.segment(f(t, 0), (f(t, 0)[0], f(t, 0)[1] - 0.05), color="ink", width=0.8)
        c.text((f(t, 0)[0], f(t, 0)[1] - 0.05), str(t), pos="below", gap=1.5, size="footnotesize")
