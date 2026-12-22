"""C1, Chapter 13, fig:dna-amount. The amount of DNA in one cell over two cycles. It is flat at one set through G1,
doubles through S, holds at two sets through G2 and M, and halves back to one set at division. The HeLa phase times
(milo2015) set the width of each phase. A plot of our own; the shape is the teaching point, not a measured trace."""

from bhb.figlib import figure, physics as ph

from _c1_13 import G1, G2, M, S, TOTAL

CODE = "C1"

# The phase edges in hours, over two cycles.
E = (0, G1, G1 + S, G1 + S + G2, TOTAL)   # one cycle: start, end G1, end S, end G2, end M


def _trace():
    """The DNA level (in sets) against time (hours) over two cycles: flat 1, rise to 2 in S, flat 2, drop to 1."""
    xs, ys = [], []
    for cyc in (0, 1):
        o = cyc * TOTAL
        xs += [o + E[0], o + E[1], o + E[2], o + E[3], o + E[4], o + E[4]]
        ys += [1, 1, 2, 2, 2, 1]
    return xs, ys


@figure("c1-13-dna-amount", size=(4.25, 2.4), aspect="auto",
        alt="A line showing the DNA in one cell over two cell cycles. Time runs along the bottom, DNA per cell up the "
            "side with marks at one set and two sets. The line is flat at one set through G1, rises as a slope through "
            "S to two sets, stays flat at two sets through G2 and M, then drops straight back to one set at division. "
            "The same shape repeats for a second cycle. G1, S, G2 and M are marked along the bottom.")
def dna_amount(c):
    f = ph.Frame(c, (0, 2 * TOTAL), (0, 2.5), box=(0, 0, 7.2, 3.0))
    f.axes(r"\text{time}", r"\text{DNA per cell}", "h", "sets", xticks=[], yticks=[1, 2], over=(0.5, 0.3))

    xs, ys = _trace()
    c.path(f.pts(xs, ys), color="accent", width=1.3)

    # name each phase along the bottom, for both cycles
    mids = [(E[i] + E[i + 1]) / 2 for i in range(4)]
    for cyc in (0, 1):
        for mid, name in zip(mids, ("G1", "S", "G2", "M")):
            p = f(cyc * TOTAL + mid, 0)
            c.text((p[0], p[1] - 0.12), name, pos="below", color="muted", size="footnotesize")
    # a faint line between the two cycles
    a, b = f(TOTAL, 0), f(TOTAL, 2.5)
    c.segment((a[0], a[1]), (b[0], b[1]), color="light", width=0.6, dash="dashed")
