"""F3, Chapter 12, fig:f3-12-acetyl-coa. Acetyl-CoA, with its alpha hydrogens and its thioester bond."""

from _f3_12 import ringed
from _f3_kit import CODE, Mol, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-12-acetyl-coa",
    size=(4.49, 2.4),
    alt="Acetyl-CoA drawn in two parts. On the left, the acetyl group: a methyl carbon joined to a carbonyl"
    " carbon, with the three alpha hydrogens on the methyl marked in the accent colour. The carbonyl"
    " carbon is joined to a sulfur atom, labelled S. On the right, a rounded block labelled coenzyme A"
    " stands for the rest of the molecule. The bond between the carbonyl and the sulfur is ringed and"
    " labelled the thioester bond. Two call-outs stand below: one points to the alpha hydrogens and reads"
    " acidic alpha hydrogens, a ready enolate, and the other points to the sulfur and its block and reads"
    " S-CoA, a good leaving group. A note reads one thioester, two jobs: a carbon nucleophile and an acyl"
    " donor.")
def acetyl_coa(c):
    inch(c)
    b = 0.44
    m = Mol(
        c,
        (1.15, 0),
        "C1:C 0,0; O1:O C1 90 =; S1:S C1 330; C2:C C1 210; H1:H C2 120; H2:H C2 210; H3:H C2 300",
        b=b,
        width=1.3,
        hi="H1 H2 H3 C2-H1 C2-H2 C2-H3",
    )
    ringed(c, m, "C1", "S1", 0.13)
    q = m["S1"]
    c.segment(q + (0.08, 0), q + (0.3, 0), width=1.3)
    c.rounded_rect(
        q[0] + 0.3, q[1] - 0.24, q[0] + 1.45, q[1] + 0.24, 0.12, fill=tint("dna", 0.8), color="ink", width=1.0
    )
    c.text((q[0] + 0.87, q[1]), "coenzyme A", pos="center")
    c.segment(m.mid("C1", "S1") + (0.06, 0.13), (1.72, 0.4), color="accent", width=0.8)
    c.text((1.76, 0.43), "the thioester bond", pos="right", gap=0, color="accent")
    c.segment(m["H3"] + (0.02, -0.1), (0.98, -0.82), color="accent", width=0.8)
    lines(c, (1.0, -0.87), "acidic alpha hydrogens,|a ready enolate", pos="below", gap=0, color="accent")
    c.segment(q + (0.19, -0.04), (2.25, -0.8), color="muted", width=0.8)
    lines(c, (2.5, -0.87), "S-CoA,|a good leaving group", pos="below", gap=0)
    c.text((1.95, -1.4), "one thioester, two jobs: a carbon nucleophile and an acyl donor", pos="center", color="muted")
