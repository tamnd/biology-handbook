"""F3, Chapter 12, fig:f3-12-claisen-strip. The Claisen condensation of two acetyl-CoA in four steps."""

from _f3_12 import coa, takes
from _f3_kit import CODE, Mol, Part, card, dots, f, inch, push  # noqa: F401
from bhb.figlib import figure

PANELS = 4


@figure("f3-12-claisen-strip",
    size=(5.29, 3.5),
    alt="Four panels in two rows of two, lettered. Panel one: an acetyl-CoA drawn as a methyl carbon, a"
    " carbonyl, and a sulfur joined to a block labelled CoA; a base drawn as B lifts an alpha hydrogen off"
    " the methyl carbon, with two curved arrows. Panel two: the enolate of the donor, its alpha carbon"
    " carrying a lone pair in the accent colour, beside a second acetyl-CoA whose carbonyl carbon is"
    " marked delta plus; a curved arrow runs from the alpha carbon to that carbonyl carbon, and a second"
    " one from the double bond onto the oxygen. Panel three: the new carbon-to-carbon bond drawn, the"
    " acceptor oxygen now an alkoxide, and two curved arrows showing the alkoxide pushing back down to"
    " reform the carbonyl and the S-CoA group going out with the pair of its bond, to leave as coenzyme A."
    " Panel four: the product, a four-carbon chain with a carbonyl two carbons from the thioester"
    " carbonyl, labelled a beta-keto thioester, with one coenzyme A released. A note reads an aldol"
    " addition, then the leaving group goes: carbon joins to carbon.")
def claisen_strip(c):
    inch(c)
    b = 0.34
    W, H = 1.285, 0.72

    def place(i, name):
        x, y = 1.31 + 2.68 * (i % 2), -1.53 * (i // 2)
        card(c, x - W, y - H, x + W, y + H)
        c.text((x - W + 0.08, y + H - 0.13), f"({'abcd'[i]})~{name}", pos="right", gap=0)
        return Part(c, (x, y))

    p = place(0, "lift the alpha H")
    m = Mol(
        p,
        (0.25, 0.0),
        "C1:C 0,0; O1:O C1 90 =; S1:S C1 330; C2:C C1 210; H1:H C2 150; H2:H C2 230; H3:H C2 300",
        b=b,
        width=1.2,
        hi="H1 C2-H1",
    )
    coa(p, m["S1"])
    takes(p, m, "H1", "C2", (-0.95, 0.12), 0, up=-0.05, bend=-0.06)
    DONOR = "C1:C 0,0; O1:O C1 90 =; S1:S C1 210; "
    p = place(1, "the enolate adds")
    m = Mol(p, (-0.4, -0.1), DONOR + "C2:C C1 330; H2:H C2 -45; H3:H C2 240", b=b, width=1.2, hi="C2")
    coa(p, m["S1"], left=True)
    q = m.lone("C2", 40, color="accent")
    p.label(m["C2"] + (0.0, 0.16), "-", pos="center", color="accent")
    n = Mol(p, (0.38, 0.08), "C3:C 0,0; O3:O C3 100 =; M:CH3 C3 262; S2:S C3 -18", b=b, width=1.2)
    coa(p, n["S2"])
    p.label(n["C3"] + (0.14, 0.1), r"\delta^{+}", pos="center", color="accent")
    push(p, q + (0.03, 0.04), n["C3"] + (-0.1, 0.0), bend=0.06)
    push(p, n.mid("C3", "O3", 0.55) + (-0.05, 0), n["O3"] + (-0.11, -0.02), bend=0.12)
    p = place(2, "reform, push out")
    m = Mol(
        p,
        (-0.4, 0.0),
        DONOR + "C2:CH2 C1 330; C3:C C2 30; O3:O- C3 90; M:CH3 C3 270; S2:S C3 340",
        b=b,
        width=1.2,
        hi="C2-C3",
        side={"C2": "below"},
    )
    coa(p, m["S1"], left=True)
    coa(p, m["S2"])
    q = m.lone("O3", 180, color="accent")
    dots(p, m["O3"] + (0.17, -0.01), 0)
    push(p, q + (-0.02, -0.04), m.mid("C3", "O3", 0.5) + (-0.03, 0), bend=-0.08)
    push(p, m.mid("C3", "S2", 0.5) + (0, 0.05), m["S2"] + (0.02, 0.1), bend=0.1)
    p = place(3, "the product")
    m = Mol(
        p,
        (-0.36, 0.1),
        DONOR + "C2:CH2 C1 330; C3:C C2 30; O3:O C3 90 =; M:CH3 C3 330",
        b=b,
        width=1.2,
        hi="C2-C3",
        side={"C2": "below"},
    )
    coa(p, m["S1"], left=True)
    p.text((-0.55, -0.42), "beta-keto thioester", pos="center", color="muted")
    n = Mol(p, (0.62, -0.36), "S9:S 0,0")
    n.lone("S9", 180, 90, 270)
    p.label((0.71, -0.24), "-", pos="center")
    coa(p, n["S9"])
    p.text((0.86, -0.59), "one CoA freed", pos="center", color="muted")
    c.text(
        (2.65, -2.42),
        "an aldol addition, then the leaving group goes: carbon joins to carbon",
        pos="center",
        color="muted",
    )
