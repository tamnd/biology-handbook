"""F3, Chapter 6, fig:f3-06-summary. Resonance spreads a charge; pH against pKa sets the charge; the amino acid has
one at each end."""

from _f3_06 import PKA, acetate
from _f3_kit import CODE, Mol, f, inch, lines, panels, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-06-summary",
    size=(5.13, 2.2),
    alt="Three panels. The left panel shows the acetate ion with its negative charge spread over two oxygens,"
    " each marked delta minus, labelled resonance spreads a charge. The middle panel states the rule:"
    " compare the pH with the pKa; an acid group is charged when the pH is above its pKa, giving a"
    " negative charge, and a base group is charged when the pH is below its pKa, giving a positive charge."
    " The right panel shows glycine as a zwitterion, plus H3N joined through CH2 to COO minus, with its"
    " plus and minus ends marked and a net charge of zero.")
def summary(c):
    inch(c)

    def left(p):
        acetate(p, (-0.32, -0.05), b=0.34)

    def rule(p):
        lines(p, (0, 0.25), f"pH above {PKA}:|acid group charged, $-$", color="dna")
        lines(p, (0, -0.2), f"pH below {PKA}:|base group charged, $+$", color="accent")

    def right(p):
        m = Mol(
            p,
            (-0.32, -0.05),
            "N:+H3N 0,0; C1 N -30; C2 C1 30; O1:O C2 90 =; O2:O- C2 -30",
            b=0.32,
            width=1.2,
            centre="C2=O1",
        )
        patch(p, [m["N"] + (-0.2, 0), m["N"]], "accent", 0.78, 0.13)
        patch(p, [m["C2"], m["O1"], m["O2"], m["O2"] + (0.07, 0)], "dna", 0.75, 0.13)

    panels(
        c,
        [
            ("resonance|spreads a charge", left, "two oxygens share it"),
            (f"compare the pH|with the {PKA}", rule, ""),
            ("the amino acid|is a zwitterion", right, "net charge $0$"),
        ],
        high=1.8,
        wide=[1.62, 1.86, 1.62],
        middle=0.0,
    )
