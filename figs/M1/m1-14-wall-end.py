"""M1, Chapter 14, fig:m1-14-wall-end. The end of the wall peptide and penicillin G, drawn with their common atoms in the
same places."""

from _m1_14 import INH, SUB, Mol, inch, lines
from bhb.figlib import figure

B = 0.33
# the common atoms: acyl carbon and nitrogen, C6, C7, N4, C3 and the acid
COMMON = ("C6 0,0; C7 C6 270; O7:O C7 225 =; N4:{n} C7 0; C3 N4 -36; C10 C3 270; O1:O C10 180 =; O2:O- C10 0; "
          "N1:{m} C6 {a}; C11 N1 {b}; O11:O C11 90 =; ")


@figure("m1-14-wall-end", size=(5.29, 2.75),
        alt="Two structures with the same atoms at the same places. Panel a, blue: the end of the wall peptide, a chain that"
            " runs from R over a peptide bond to a carbon with a methyl group, a second peptide bond, a second carbon with a"
            " methyl group and a carboxylate. Panel b, orange: penicillin G, in which the same chain is tied into a ring of"
            " four atoms joined to a ring of five atoms with a sulfur. In both a red bond joins the carbon with the"
            " double-bonded oxygen to the nitrogen.")
def draw(c):
    inch(c)
    y = 1.52
    x = 1.25
    left = COMMON.format(n="NH", m="NH", a=162, b=198)
    Mol(c, (x, y), left + "C5:CH3 C6 50; C2:CH3 C3 40; R:R C11 162", b=B, base=SUB, hi="C7-N4", side={"N1": "below", "N4": "above"})
    lines(c, (x + 0.05, 0.36), "end of the|wall peptide", pos="below")
    x = 3.80
    Mol(c, (x, y), left.replace("N4:NH", "N4:N") + "C5 C6 0; S C5 36; C2 S -72; C12:CH3 C2 50; C13:CH3 C2 -10; R C11 162", rings="C5-N4 C2-C3", b=B, base=INH, hi="C7-N4",
            side={"N1": "below"})
    lines(c, (x + 0.05, 0.36), "penicillin G", pos="below")
    lines(c, (1.3, -0.24), "(a) what the enzyme cuts", pos="center")
    lines(c, (3.85, -0.24), "(b) what blocks it", pos="center")
