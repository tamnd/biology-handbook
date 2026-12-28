"""F3, Chapter 13, fig:f3-13-opening-plate. Bread browns when nitrogen joins a carbonyl; flat rings with nitrogen
are the letters of DNA."""

from _f3_13 import loop
from _f3_kit import CODE, Mol, f, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-13-opening-plate",
    size=(5.29, 3.5),
    alt="A plate in two halves joined by an arrow. On the left, a piece of bread browns in a toaster. A"
    " close-up shows the chemistry of the browning: an amino acid brings a nitrogen with a lone pair to"
    " the carbonyl carbon of a sugar, a curved arrow runs from the nitrogen to the carbon, water leaves,"
    " and a new carbon-to-nitrogen double bond forms, labelled an imine or Schiff base. On the right, flat"
    " six-membered rings carrying nitrogen are drawn as the brown products and, below them, the bases of"
    " DNA as flat bars, paired across a ladder and stacked. A caption reads nitrogen joins a carbonyl to"
    " make an imine, and flat rings that carry nitrogen are the stable letters of the code.")
def opening_plate(c):
    inch(c)
    c.rounded_rect(0.18, 0.62, 0.78, 1.25, 0.14, fill=tint("energy", 0.55), color="energy", width=1.0)
    c.rounded_rect(0.05, 0.3, 0.92, 0.88, 0.1, fill=tint("ink", 0.8), color="ink", width=1.1)
    c.segment((0.18, 0.76), (0.78, 0.76), width=1.0, color="muted")
    c.circle((0.79, 0.52), 0.045, fill="ink", color="ink")
    c.text((0.48, 0.12), "bread browns", pos="center")
    m = Mol(c, (1.75, 0.95), "C:C 0,0; O:O C 90 =; H1:H C 210; C1 C 330; C2 C1 -30; O2:OH C1 60", b=0.34, width=1.2)
    c.text((2.0, 1.36), "a sugar", pos="right", gap=0, color="muted")
    n = Mol(c, (1.75, 0.35), "N:H2N 0,0; C1 N -30; C2:COO- C1 30; R1:R C1 270", b=0.32, width=1.2, base="dna")
    q = n.lone("N", 90, color="accent")
    push(c, q + (-0.03, 0.04), m["C"] + (-0.02, -0.1), bend=0.05)
    push(c, m.mid("C", "O", 0.5) + (-0.05, 0), m["O"] + (-0.11, -0.02), bend=0.12)
    c.arrow((1.45, 0.12), (1.45, -0.28), width=1.0)
    c.label((1.38, -0.09), f("-H2O"), pos="left", gap=0, color="dna")
    Mol(
        c,
        (0.95, -0.72),
        "C:C 0,0; H1:H C 240; C3 C 150; C4 C3 210; O2:HO C3 90; N:N C 30 =; C1 N -30; C2:COO- C1 30; R1:R C1 270",
        b=0.32,
        width=1.2,
        hi="C N C=N",
    )
    c.text((1.1, -1.27), "an imine, a Schiff base", pos="center", color="accent")
    c.arrow((2.62, 0.1), (3.0, 0.1), width=1.3)
    loop(c, (3.5, 0.95), "C1 C2 N3 C4 C5 C6", b=0.22, hi="N3")
    loop(c, (4.15, 0.95), "N1 C2 C3 N4 C5 C6", b=0.22, hi="N1 N4")
    m = loop(c, (4.78, 0.95), "C1 C2 N3 C4 C5 C6", b=0.22, start=60, hi="N3")
    c.text((4.15, 0.48), "brown aromatic rings", pos="center")
    for i in range(4):
        y = 0.12 - 0.27 * i
        k = i % 2
        cut = 4.27 if k else 4.03
        c.rounded_rect(
            3.6, y - 0.06, cut - 0.05, y + 0.06, 0.04, fill=tint("dna" if k else "accent", 0.55), color="ink", width=0.8
        )
        c.rounded_rect(
            cut + 0.05, y - 0.06, 4.7, y + 0.06, 0.04, fill=tint("accent" if k else "dna", 0.55), color="ink", width=0.8
        )
        c.segment((cut - 0.05, y), (cut + 0.05, y), color="accent", width=1.1, dash="dotted")
    for x in (3.55, 4.75):
        c.segment((x, 0.27), (x, -0.84), color="muted", width=4.0)
    c.text((4.15, -1.05), "the bases of DNA stack and pair", pos="center")
    lines(
        c,
        (2.63, -1.45),
        "nitrogen joins a carbonyl to make an imine, and flat rings|that carry nitrogen spell the code",
        pos="below",
        gap=0,
        color="muted",
    )
