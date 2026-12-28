"""F2, Chapter 7, fig:mole-bridge. The mole as the bridge from a mass you can weigh to a count you cannot see.

Three boxes: mass in grams, amount in moles, number of entities. The molar mass M links mass and moles; the
Avogadro constant links moles and number. You move left to right by dividing, and right to left by multiplying.
"""

from _f2_07 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

BOXES = [
    (r"mass\\(grams)", r"you\\weigh it", "water"),
    (r"amount\\(moles)", r"the chemist's\\count", "plastid"),
    (r"number\\of entities", r"too many\\to count", "signal"),
]
LINKS = [("$\\div M$", "$\\times M$"), ("$\\times N_\\mathrm{A}$", "$\\div N_\\mathrm{A}$")]
BW, GAP = 1.2, 0.8     # inches


@figure("f2-07-mole-bridge", size=(w(1), 1.6),
        alt="Three boxes in a row. The left box is mass in grams, marked you weigh it. The middle box is amount in"
            " moles, marked the chemist's count. The right box is number of entities, marked too many to count."
            " Between the mass box and the moles box, an arrow to the right is labelled divide by the molar mass M,"
            " and an arrow to the left is labelled multiply by M. Between the moles box and the number box, an arrow"
            " to the right is labelled multiply by the Avogadro constant, and an arrow to the left is labelled"
            " divide by the Avogadro constant.")
def mole_bridge(c):
    for i, (title, sub, col) in enumerate(BOXES):
        x = i * (BW + GAP)
        c.rounded_rect(x, -0.5, x + BW, 0.5, 0.08, fill=tint(col, 0.72), width=1.0)
        lines(c, (x + BW / 2, 0.23), title)
        c.segment((x + 0.15, 0), (x + BW - 0.15, 0), color="muted", width=0.6)
        lines(c, (x + BW / 2, -0.23), sub, color="mutedtext")
    for i, (right, left) in enumerate(LINKS):
        a, b = i * (BW + GAP) + BW + 0.05, (i + 1) * (BW + GAP) - 0.05
        c.arrow((a, 0.12), (b, 0.12), width=1.1)
        c.arrow((b, -0.12), (a, -0.12), width=1.1)
        c.text(((a + b) / 2, 0.14), right, pos="above")
        c.text(((a + b) / 2, -0.14), left, pos="below")
