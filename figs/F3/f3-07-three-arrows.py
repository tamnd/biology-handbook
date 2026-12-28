"""F3, Chapter 7, fig:f3-07-three-arrows. The curved arrow, the resonance arrow and the equilibrium arrows, and their
meanings."""

from _f3_kit import CODE, both, inch, lines, look, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-three-arrows", size=(5.02, 2.1),
        alt="Three rows, each with an arrow and a meaning. The top row shows a curved arrow with a full head,"
            " labelled curved arrow, and the meaning one pair of electrons moves, a bond is made or broken. The"
            " middle row shows a straight double-headed arrow with a full head at each end, labelled resonance"
            " arrow, and the meaning one molecule, two pictures, the real one is their blend. The bottom row shows"
            " two stacked half-arrows pointing in opposite directions, labelled equilibrium arrows, and the"
            " meaning one reaction runs both ways to a balance. A note reads same look, three meanings: do not mix"
            " them up.")
def three_arrows(c):
    inch(c)
    rows = (("curved arrow", "one pair of electrons moves;|a bond is made or broken"),
            ("resonance arrow", "one molecule, two pictures;|the real one is their blend"),
            ("equilibrium arrows", "one reaction runs both ways|to a balance"))
    for i, (name, words) in enumerate(rows):
        y = -0.55 * i
        if i == 0:
            push(c, (0.05, y - 0.08), (0.8, y - 0.08), bend=0.2, width=1.5)
        elif i == 1:
            c.arrow((0.05, y), (0.8, y), width=1.5, both=True)
        else:
            both(c, 0.05, 0.8, y)
        c.text((1.05, y), name, pos="right")
        lines(c, (2.6, y), words, pos="right", align="left", gap=0)
        if i:
            c.segment((0, y + 0.275), (4.75, y + 0.275), color="light", width=0.7)
    c.text((2.4, -1.52), "same look, three meanings: do not mix them up", pos="center", color="muted")
