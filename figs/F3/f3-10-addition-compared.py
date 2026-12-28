"""F3, Chapter 10, fig:f3-10-addition-compared. The alkene takes the electrophile first, the carbonyl group the
nucleophile first."""

from _f3_10 import carbonyl
from _f3_kit import CODE, Mol, card, f, go, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-addition-compared",
    size=(5.02, 3.1),
    alt="Two rows. The top row is headed carbon-to-carbon double bond: a double bond, then a proton adds"
    " first to one carbon leaving a carbocation marked with a plus, then a nucleophile adds to the"
    " positive carbon. A label reads electrophile first, through a carbocation. The bottom row is headed"
    " carbonyl group: a carbon-to-oxygen double bond with the carbon marked delta plus, then a nucleophile"
    " adds first to the carbon and the pair goes onto the oxygen to give an alkoxide marked with a minus."
    " A label reads nucleophile first, through an alkoxide. A note reads the two additions run in opposite"
    " orders because the two double bonds have opposite charge on their carbon.")
def addition_compared(c):
    inch(c)
    b = 0.36
    for y, title, note in (
        (0.0, "carbon-to-carbon double bond", "electrophile first, through a carbocation"),
        (-1.62, "carbonyl group", "nucleophile first, through an alkoxide"),
    ):
        card(c, 0, y - 0.72, 4.95, y + 0.82)
        c.text((0.1, y + 0.68), title, pos="right", gap=0)
        c.text((4.85, y - 0.58), note, pos="left", gap=0, color="accent")
        go(c, 1.42, 1.76, y)
        go(c, 3.3, 3.64, y)
    y = 0.0
    m = Mol(c, (0.5, y), "C1:C 0,0; C2:C C1 0 =; C3 C1 120; C4 C1 240; C5 C2 60; C6 C2 -60", b=b, width=1.2)
    c.label((1.2, y + 0.4), f("H+"), pos="center", color="accent")
    push(c, m.mid("C1", "C2", 0.5) + (0, 0.05), (1.1, y + 0.36), bend=0.1)
    m = Mol(
        c,
        (2.35, y),
        "C1:C 0,0; C2:C+ C1 0; C3 C1 130; C4 C1 230; H:H C1 180; C5 C2 60; C6 C2 -60",
        b=b,
        width=1.2,
        hi="H C1-H C2",
    )
    n = Mol(c, (3.2, y + 0.42), "N:Nu- 0,0")
    q = n.lone("N", 180, color="dna")
    push(c, q + (-0.05, 0.0), m["C2"] + (0.09, 0.11), bend=0.1)
    Mol(
        c,
        (4.1, y),
        "C1:C 0,0; C2:C C1 0; C3 C1 130; C4 C1 230; H:H C1 180; C5 C2 50; C6 C2 -50; N:Nu C2 0",
        b=0.33,
        width=1.2,
        hi="H C1-H",
    )
    y = -1.62
    m = carbonyl(c, (0.5, y), b=b, lone=())
    n = Mol(c, (0.62, y + 0.44), "N:Nu- 0,0", base="dna")
    q = n.lone("N", -95, color="accent")
    push(c, q + (-0.02, -0.04), m["C"] + (0.02, 0.1), bend=-0.02)
    push(c, m.mid("C", "O") + (0, -0.05), m["O"] + (0, -0.12), bend=-0.1)
    Mol(c, (2.4, y), "C:C 0,0; N:Nu C 90; O:O- C 0; C1 C 180; C2 C 270", b=b, width=1.2, hi="O C-O")
    c.label((3.47, y + 0.03), f("+H+"), pos="above", color="muted")
    Mol(c, (4.2, y), "C:C 0,0; N:Nu C 90; O:OH C 0; C1 C 180; C2 C 270", b=b, width=1.2)
