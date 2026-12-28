"""F3, Chapter 10, fig:f3-10-aldehyde-ketone. An aldehyde has a hydrogen on the carbonyl carbon, a ketone has two carbon
atoms on it."""

from _f3_kit import CODE, Mol, card, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-aldehyde-ketone", size=(5.29, 3.1),
        alt="Two columns. The left column is headed aldehyde: the carbonyl carbon carries at least one hydrogen,"
            " drawn as C H O at the end of a chain. Two examples are drawn, formaldehyde written H C H O and"
            " glyceraldehyde, a three-carbon sugar with a C H O at one end. The right column is headed ketone: the"
            " carbonyl carbon carries two carbons, drawn as a C double bond O inside a chain. Two examples are"
            " drawn, acetone with a carbonyl between two methyl groups, and dihydroxyacetone, a three-carbon sugar"
            " with the carbonyl on the middle carbon. A note reads an aldehyde carries a hydrogen on the carbonyl"
            " carbon; a ketone carries two carbons.")
def aldehyde_ketone(c):
    inch(c)
    for x, title, note in ((0, "aldehyde", "a hydrogen on the carbon"), (2.65, "ketone", "two carbons on the carbon")):
        card(c, x, -1.55, x + 2.55, 1.2)
        c.text((x + 1.275, 1.02), title, pos="center")
        c.text((x + 1.275, 0.12), note, pos="center", color="accent")
    b = 0.36
    Mol(c, (1.275, 0.48), "C:C 0,0; O:O C 90 =; R:R C 210; H:H C 330", b=b, width=1.2, hi="H C-H")
    Mol(c, (3.925, 0.48), "C:C 0,0; O:O C 90 =; Q1:C C 210; Q2:C C 330", b=b, width=1.2, hi="Q1 Q2 C-Q1 C-Q2")
    b = 0.29
    Mol(c, (0.5, -0.7), "C:C 0,0; O:O C 90 =; H1:H C 210; H2:H C 330", b=b, hi="H1 H2 C-H1 C-H2")
    Mol(c, (1.47, -0.7), "C1:C 0,0; O1:O C1 90 =; H:H C1 210; C2 C1 -30; O2:OH C2 -90 >; C3 C2 30; O3:OH C3 -30", b=b, hi="H C1-H")
    Mol(c, (3.22, -0.7), "C 0,0; O:O C 90 =; C1:H3C C 210; C2:CH3 C 330", b=b, hi="C1 C2 C-C1 C-C2")
    Mol(c, (4.45, -0.7), "C 0,0; O:O C 90 =; C1 C 210; O1:HO C1 150; C3 C 330; O3:OH C3 30", b=b, hi="C-C1 C-C3")
    for x, words in ((0.5, "formaldehyde"), (1.8, "glyceraldehyde"), (3.22, "acetone"), (4.45, "dihydroxyacetone")):
        c.text((x, -1.4), words, pos="center")
