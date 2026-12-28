"""F3, Chapter 3, fig:f3-03-carbonyl-preview. Pyruvate with its carbonyl group, and a close view of the pull of the
oxygen."""

from _f3_03 import CO
from _f3_kit import CODE, Mol, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-carbonyl-preview", size=(4.49, 1.9),
        alt="On the left, the line structure of pyruvate with its carbonyl group, a carbon double bonded to an"
            " oxygen, lit on a purple patch, labelled the hub of metabolism. On the right, a close view of the"
            " carbonyl bond: a carbon joined to an oxygen by a double line, with a small plus delta under the"
            " carbon and a small minus delta under the oxygen, and an arrow showing the oxygen pulling the shared"
            " electrons. A note says the carbon is left a little positive, the oxygen a little negative.")
def carbonyl_preview(c):
    inch(c)
    m = Mol(c, (0.25, 0.1), "C3 0,0; C2 C3 30; O2 C2 90 =; C1 C2 -30; O1 C1 -90 =; O3:O- C1 30", b=0.32, width=1.1)
    m.patch("C2 O2", CO)
    lines(c, (0.72, -0.62), "pyruvate|the hub of metabolism", pos="below", gap=0)
    m = Mol(c, (2.95, 0.12), "C1:C 0,0; O C1 0 = 2.2; R1:R C1 125; R2:R C1 -125", b=0.36, width=1.3)
    m.patch("C1 O", CO, r=0.15)
    c.label((2.98, -0.08), r"\delta^{+}", pos="below", color="accent")
    c.label((3.74, -0.08), r"\delta^{-}", pos="below", color="accent")
    c.arrow((3.15, 0.36), (3.67, 0.36), color="accent", width=1.1)
    lines(c, (3.62, 0.4), "the oxygen pulls|the shared electrons", pos="above", gap=0)
    lines(c, (3.3, -0.62), "the carbon is left a little positive,|the oxygen a little negative", pos="below", gap=0)
