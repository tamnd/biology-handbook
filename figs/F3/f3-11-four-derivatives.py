"""F3, Chapter 11, fig:four-derivatives. One acyl group, four partners."""

from _f3_11 import CODE, carbonyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four molecules in a row, each an acyl group R-C double bond O joined to a different atom, with the shared"
       " acyl part drawn the same in each. The ester: joined to O-R, labelled ester, found in fats. The amide:"
       " joined to N with two hydrogens, labelled amide, found in proteins, with the carbon-to-nitrogen bond marked"
       " as the amide or peptide bond. The thioester: joined to S-R, labelled thioester, found in acetyl-CoA. The"
       " anhydride: joined to O-C double bond O-R, a second acyl group, labelled anhydride. Under the row a note"
       " reads one acyl group, four partners: oxygen, nitrogen, sulphur, and a second acyl group.")

DERIVS = [
    (1.6, r"\mathrm{O{-}R}", "ester", "found in fats"),
    (4.4, r"\mathrm{NH_2}", "amide", "found in proteins"),
    (7.2, r"\mathrm{S{-}R}", "thioester", "found in acetyl-CoA"),
    (10.0, r"\mathrm{O{-}CO{-}R}", "anhydride", "a second acyl group"),
]


@figure("f3-11-four-derivatives", size=(w(1), 2.6), aspect="auto", alt=ALT)
def four_derivatives(c):
    y = 1.85
    for x, partner, name, note in DERIVS:
        c.label((x - 0.55, y), r"\mathrm{R}", pos="center", size="small", color="ink")
        c.segment((x - 0.38, y), (x - 0.12, y), color="ink", width=0.9)
        carbonyl(c, (x, y), color="ink")
        c.segment((x + 0.12, y), (x + 0.36, y), color="accent", width=0.9)
        c.label((x + 0.68, y), partner, pos="center", size="small", color="accent")
        c.text((x, y - 0.75), name, pos="center", size="footnotesize", color="accent")
        c.text((x, y - 1.05), note, pos="center", size="scriptsize", color="mutedtext")
    # mark the amide bond
    c.text((4.4 + 0.1, y + 0.72), "the amide or peptide bond", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((4.5, y + 0.55), (4.5, y + 0.14), color="muted", width=0.6)

    c.text((5.7, 0.4), "one acyl group, four partners: oxygen, nitrogen, sulphur, and a second acyl group",
           pos="center", size="footnotesize", color="ink")
