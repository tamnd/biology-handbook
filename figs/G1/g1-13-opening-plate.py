"""G1, Chapter 13, fig:opening-plate. The four o'clock cross of Correns: a cross and its reverse give offspring that

match the mother's branch, not the father's. A green-leaved mother gives green young; a white-leaved mother gives
white young that cannot live. The reciprocal crosses disagree, so the gene does not follow Mendel's rules
[@correns1909].
"""

from _g1_13 import CODE, LEAF, LEAF_PALE, leafy_branch, seedlings, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-13-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="Two crosses of the four o'clock plant, side by side, that are the reverse of each other. On the left, a"
            " branch with green leaves is the mother and a branch with white leaves is the father; an arrow leads to a"
            " pot of green seedlings. On the right, a branch with white leaves is the mother and a branch with green"
            " leaves is the father; an arrow leads to a pot of pale white seedlings that are dying. A label reads: the"
            " young match the mother's branch, not the father's.")
def opening_plate(c):
    def panel(x0, mother_green):
        mcol = LEAF if mother_green else LEAF_PALE
        fcol = LEAF_PALE if mother_green else LEAF
        leafy_branch(c, x0, 3.0, mcol)
        leafy_branch(c, x0 + 1.9, 3.0, fcol)
        c.text((x0 + 0.95, 3.6), "x", pos="center", size="footnotesize", color="mutedtext")
        c.text((x0, 2.75), "mother", pos="below", size="footnotesize", color="mutedtext")
        c.text((x0 + 1.9, 2.75), "father", pos="below", size="footnotesize", color="mutedtext")
        c.arrow((x0 + 0.95, 2.6), (x0 + 0.95, 1.65), color="muted", width=1.0)
        seedlings(c, x0 + 0.95, 0.75, LEAF if mother_green else LEAF_PALE, dying=not mother_green)

    panel(1.1, True)
    c.segment((5.4, 0.15), (5.4, 5.0), color="light", width=0.8)
    panel(6.3, False)
    c.text((5.4, -0.2), "the young match the mother's branch, not the father's", pos="center", size="footnotesize")
