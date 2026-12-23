"""F3, Chapter 7, fig:three-arrows. Three arrows that look alike and mean different things."""

from _f3_07 import CODE, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three rows, each with an arrow and a meaning. The top row shows a curved arrow with a full head, labelled"
       " curved arrow, and the meaning one pair of electrons moves, a bond is made or broken. The middle row shows a"
       " straight double-headed arrow with a full head at each end, labelled resonance arrow, and the meaning one"
       " molecule, two pictures, the real one is their blend. The bottom row shows two stacked half-arrows pointing"
       " in opposite directions, labelled equilibrium arrows, and the meaning one reaction runs both ways to a"
       " balance. A note reads same look, three meanings: do not mix them up.")


@figure("f3-07-three-arrows", size=(w(0.95), 2.9), aspect="auto", alt=ALT)
def three_arrows(c):
    rows = [2.4, 1.6, 0.85]
    ax = 1.6
    c.path([(3.0, 0.45), (3.0, 2.7)], color="light", width=0.8)
    # row 1: curved arrow
    push(c, (ax - 0.8, rows[0] - 0.1), (ax, rows[0] + 0.28), (ax + 0.8, rows[0] - 0.1), width=1.2)
    c.text((ax, rows[0] - 0.45), "curved arrow", pos="center", size="footnotesize", color="ink")
    c.text((3.3, rows[0]), "one pair of electrons moves; a bond is made or broken",
           pos="right", size="footnotesize", color="mutedtext")
    # row 2: resonance arrow (straight, double-headed)
    c.path([(ax - 0.8, rows[1]), (ax + 0.8, rows[1])], color="ink", width=1.2, arrow="<->")
    c.text((ax, rows[1] - 0.35), "resonance arrow", pos="center", size="footnotesize", color="ink")
    c.text((3.3, rows[1]), "one molecule, two pictures; the real one is their blend",
           pos="right", size="footnotesize", color="mutedtext")
    # row 3: equilibrium arrows (two stacked half-arrows)
    c.path([(ax - 0.8, rows[2] + 0.07), (ax + 0.8, rows[2] + 0.07)], color="ink", width=1.0, arrow="->")
    c.path([(ax + 0.8, rows[2] - 0.07), (ax - 0.8, rows[2] - 0.07)], color="ink", width=1.0, arrow="->")
    c.text((ax, rows[2] - 0.4), "equilibrium arrows", pos="center", size="footnotesize", color="ink")
    c.text((3.3, rows[2]), "one reaction runs both ways to a balance",
           pos="right", size="footnotesize", color="mutedtext")
    # note
    c.text((4.3, 0.3), "same look, three meanings: do not mix them up",
           pos="center", size="footnotesize", color="ink")
