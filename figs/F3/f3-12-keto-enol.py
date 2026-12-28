"""F3, Chapter 12, fig:f3-12-keto-enol. One alpha hydrogen goes from the carbon to the oxygen: the keto form and the
enol form."""

from _f3_kit import CODE, Mol, both, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-keto-enol",
    size=(4.75, 2.2),
    alt="A carbonyl compound drawn in two forms joined by a double-headed equilibrium arrow. On the left, the"
    " keto form: a carbonyl carbon double-bonded to oxygen, with an alpha carbon carrying a hydrogen"
    " marked in the accent colour. Three curved arrows show a lone pair of the oxygen taking the alpha"
    " hydrogen, the pair of the carbon-to-hydrogen bond making the carbon-to-carbon double bond, and the"
    " pair of the carbonyl double bond going onto the oxygen. On the right, the enol form: a"
    " carbon-to-carbon double bond with an O H group on the former carbonyl carbon. A label under the left"
    " reads keto form, common, and under the right reads enol form, the reactive trace. A note reads one"
    " alpha hydrogen moves from the carbon to the oxygen.")
def keto_enol(c):
    inch(c)
    b = 0.48
    m = Mol(
        c,
        (1.05, 0),
        "C1:C 0,0; O1:O C1 90 =; R1:R C1 330; C2:C C1 210; H1:H C2 105; H2:H C2 185; H3:H C2 270",
        b=b,
        width=1.2,
        hi="H1 C2-H1",
    )
    q = m.lone("O1", 180, color="accent")
    push(c, q + (-0.04, -0.02), m["H1"] + (0.0, 0.1), bend=0.12)
    push(c, m.mid("C2", "H1", 0.45) + (0.045, 0.0), m.mid("C2", "C1", 0.5) + (-0.02, 0.05), bend=-0.03)
    push(c, m.mid("C1", "O1", 0.5) + (0.05, 0), m["O1"] + (0.11, -0.02), bend=-0.14)
    c.text((0.95, -0.93), "keto form, common", pos="center")
    both(c, 2.05, 2.6, 0.0)
    m = Mol(
        c,
        (3.75, 0),
        "C1:C 0,0; O1:O C1 90; H1:H O1 180; R1:R C1 330; C2:C C1 210 =; H2:H C2 150; H3:H C2 270",
        b=b,
        width=1.2,
        hi="H1 O1-H1",
    )
    c.text((3.65, -0.93), "enol form, the reactive trace", pos="center", color="accent")
    c.text((2.35, -1.22), "one alpha hydrogen moves from the carbon to the oxygen", pos="center", color="muted")
