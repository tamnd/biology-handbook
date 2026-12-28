"""F3, Chapter 2, fig:f3-02-other-atoms. The same short frame with an oxygen, a nitrogen, an acid group and its charged
form."""

from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-other-atoms", size=(5.29, 1.6),
        alt="Four skeletal formulas in a row, each built on a short two-carbon zigzag. First, labelled ethanol,"
            " the zigzag ends in O H; below it, O-H drawn. Second, labelled ethylamine, the zigzag ends in N H2;"
            " below it, N-H drawn. Third, labelled acetic acid, a carbon joined to one O by a double bond and to"
            " an O H by a single bond; below it, two kinds of O. Fourth, labelled acetate, the same frame but the"
            " single-bonded oxygen carries a minus sign and no H; below it, a charge drawn.")
def other_atoms(c):
    inch(c)
    for x, title, spec, hi, note in (
            (0.0, "ethanol", "C1 0,0; C2 C1 30; O:OH C2 -30", "O C2-O", r"$\mathrm{O{-}H}$ drawn"),
            (1.35, "ethylamine", "C1 0,0; C2 C1 30; N:NH2 C2 -30", "N C2-N", r"$\mathrm{N{-}H}$ drawn"),
            (2.8, "acetic acid", "C1 0,0; C2 C1 30; O1 C2 90 =; O2:OH C2 -30", "O1 O2 C2=O1 C2-O2", "two kinds of O"),
            (4.2, "acetate", "C1 0,0; C2 C1 30; O1 C2 90 =; O2:O- C2 -30", "O1 O2 C2=O1 C2-O2", "a charge drawn")):
        Mol(c, (x, 0), spec, b=0.34, hi=hi, width=1.2)
        c.text((x + 0.34, 0.86), title)
        c.text((x + 0.34, -0.38), note, color="muted")
