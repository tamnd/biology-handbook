"""M1, Chapter 2, fig:m1-02-one-amino-acid. The four groups, the two mirror forms, and residues in a chain."""

from _m1_02 import CODE, Mol, f, inch, patch, say  # noqa: F401
from bhb.figlib import figure


@figure("m1-02-one-amino-acid",
    size=(5.3, 3.25),
    alt="Panel a: a carbon atom in the middle with four bonds. At the left N H 3 with a plus sign, at the right C O O"
    " with a minus sign, at the top H, and at the bottom a shaded box with the letter R, the side chain. Panel b:"
    " L-alanine and D-alanine as mirror pictures on the two sides of a dashed mirror line, each with a wedge to the"
    " amino group and a hashed bond to the hydrogen. Panel c: a chain of four residues with a zigzag backbone from N"
    " at the left to C at the right and four shaded side chains, R1 to R4, that point up and down by turns.")
def draw_one_amino_acid(c):
    inch(c)
    # (a) the four groups
    say(c, (0.0, 3.1), "(a)~an amino acid", pos="right", gap=0)
    m = Mol(c, (0.95, 2.35), "CA:C 0,0; N:H3N+ CA 180; CO:COO- CA 0; HA:H CA 90; RA:R CA -90", b=0.4)
    m.patch("RA", r=0.11)
    say(c, m["RA"] + (0.17, -0.02), "side chain", pos="right", gap=0, color="accent")
    # (b) the mirror forms
    say(c, (2.2, 3.1), "(b)~two mirror forms of alanine", pos="right", gap=0)
    spec = "CA:C 0,0; CO:COO- CA 90; CB:{} CA {}; N:{} CA {} >; HA:H CA 270 /"
    Mol(c, (3.02, 2.35), spec.format("H3C", 200, "NH3+", 340), b=0.4)
    Mol(c, (4.45, 2.35), spec.format("CH3", 340, "H3N+", 200), b=0.4)
    c.segment((3.74, 1.72), (3.74, 2.92), color="muted", dash="dashed", width=1.0)
    say(c, (3.02, 1.72), "L-alanine")
    say(c, (4.45, 1.72), "D-alanine")
    # (c) the chain
    say(c, (0.0, 1.38), "(c)~four residues in a chain", pos="right", gap=0)
    b, spec, last = 0.36, ["N1:H3N+ 0,0"], "N1"
    up = 30
    names = []
    for i in range(1, 5):
        s = 1 if i % 2 else -1
        spec.append(f"CA{i} {last} {30 * s}")
        spec.append(f"RR{i}:R{i} CA{i} {90 * s}")
        spec.append(f"C{i} CA{i} {-30 * s}")
        spec.append(f"O{i} C{i} {-90 * s} =")
        if i < 4:
            spec.append(f"N{i + 1}:N C{i} {30 * s}")
            spec.append(f"H{i + 1} N{i + 1} {90 * s} - 0.8")
            last = f"N{i + 1}"
        else:
            spec.append(f"OE:O- C{i} {30 * s}")
        names.append(f"RR{i}")
    m = Mol(c, (0.55, 0.6), "; ".join(spec), b=b)
    for n in names:
        patch(c, [m[n] - (0.02, 0), m[n] + (0.04, 0)], "accent", 0.78, 0.1)
    say(c, (0.0, 0.12), "N end", pos="right", gap=0)
    say(c, (5.25, 0.12), "C end", pos="left", gap=0)
