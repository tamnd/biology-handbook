"""F3, Chapter 12, fig:f3-12-opening-plate. An alpha carbon becomes a nucleophile and joins to a second carbonyl;
aldolase cuts such a bond in a sugar."""

from _f3_12 import beads, ringed, takes
from _f3_kit import CODE, Mol, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-opening-plate",
    size=(5.29, 3.4),
    alt="A carbonyl compound at the left of the plate, a carbon joined to an oxygen by a double bond, with"
    " the carbon next to it marked as the alpha carbon and one of its hydrogens coloured. A base drawn as"
    " B lifts that hydrogen away, with two curved arrows, and the carbon turns into a nucleophile, drawn"
    " reaching across to the carbon of a second carbonyl. A new carbon-to-carbon bond forms between the"
    " two, and the join is ringed. Below, the same bond is cut: a six-carbon sugar,"
    " fructose-1,6-bisphosphate, drawn as six balls with a phosphate at each end, breaks in the middle"
    " into two three-carbon pieces. A caption reads the carbon next to a carbonyl: the one place a cell"
    " turns a carbon into a nucleophile, to join carbon to carbon and to cut a sugar in two.")
def opening_plate(c):
    inch(c)
    b = 0.36
    m = Mol(
        c,
        (0.35, 0.0),
        "C1:C 0,0; O1:O C1 90 =; R1:R C1 210; C2:C C1 330; H2:H C2 -45; H3:H C2 240; H1:H C2 30",
        b=b,
        width=1.2,
        hi="H1 C2-H1",
    )
    takes(c, m, "H1", "C2", (1.42, 0.12), 180, bend=0.06)
    c.text((0.75, -0.7), "the alpha carbon", pos="center")
    c.arrow((1.5, -0.05), (1.7, -0.05), width=1.0)
    m = Mol(
        c,
        (2.0, 0.0),
        "C1:C 0,0; O1:O C1 90 =; R1:R C1 210; C2:C C1 330; H2:H C2 -45; H3:H C2 240",
        b=b,
        width=1.2,
        hi="C2",
    )
    q = m.lone("C2", 30, color="accent")
    c.label(m["C2"] + (0.05, 0.17), "-", pos="center", color="accent")
    n = Mol(c, (3.1, 0.0), "C3:C 0,0; O3:O C3 90 =; H4:H C3 215; R3:R C3 330", b=b, width=1.2)
    push(c, q + (0.04, 0.03), n["C3"] + (-0.1, 0.02), bend=0.09)
    push(c, n.mid("C3", "O3", 0.55) + (0.05, 0), n["O3"] + (0.11, -0.02), bend=-0.12)
    c.text((2.55, -0.7), "a carbon nucleophile", pos="center", color="accent")
    c.arrow((3.6, -0.05), (3.8, -0.05), width=1.0)
    m = Mol(
        c,
        (4.12, 0.0),
        "C1:C 0,0; O1:O C1 90 =; R1:R C1 210; C2:CH2 C1 330; C3:C C2 30; O3:OH C3 90; R3:R C3 330; H3:H C3 270",
        b=0.33,
        width=1.2,
        side={"C2": "below"},
        hi="C2-C3",
    )
    ringed(c, m, "C2", "C3", 0.11)
    c.text((4.5, -0.7), "a new C to C bond", pos="center", color="accent")
    y = -1.25
    beads(c, 0.55, y, 6, 0.26, 0.065, "lr")
    c.segment((1.2, y + 0.2), (1.2, y - 0.2), color="accent", width=1.4, dash="dashed")
    c.text((1.2, y - 0.35), "fructose-1,6-bisphosphate", pos="center")
    go(c, 2.45, 2.8, y)
    beads(c, 3.2, y, 3, 0.26, 0.065, "l")
    c.label((4.0, y), "+", pos="center")
    beads(c, 4.3, y, 3, 0.26, 0.065, "r")
    c.text((3.95, y - 0.35), "two three-carbon pieces", pos="center")
    lines(
        c,
        (2.6, y - 0.58),
        "the carbon next to a carbonyl: the one place a cell turns a carbon into a nucleophile,|to join carbon to carbon and to cut a sugar in two",
        pos="below",
        gap=0,
        color="muted",
    )
