"""F3, Chapter 10, fig:aldehyde-ketone. An aldehyde carries a hydrogen on the carbonyl carbon; a ketone two carbons."""

from _f3_10 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns. The left column is headed aldehyde: the carbonyl carbon carries at least one hydrogen, drawn as"
       " C H O at the end of a chain. Two examples are drawn, formaldehyde written H C H O and glyceraldehyde, a"
       " three-carbon sugar with a C H O at one end. The right column is headed ketone: the carbonyl carbon carries"
       " two carbons, drawn as a C double bond O inside a chain. Two examples are drawn, acetone with a carbonyl"
       " between two methyl groups, and dihydroxyacetone, a three-carbon sugar with the carbonyl on the middle carbon."
       " A note reads an aldehyde carries a hydrogen on the carbonyl carbon; a ketone carries two carbons.")


@figure("f3-10-aldehyde-ketone", size=(w(1), 3.1), aspect="auto", alt=ALT)
def aldehyde_ketone(c):
    def vcarbonyl(cx, cy, color="ink"):
        c.label((cx, cy), r"\mathrm{C}", pos="center", size="small", color=color)
        double_bond(c, (cx, cy + 0.17), (cx, cy + 0.44), offset=0.045, color=color, width=0.9)
        c.label((cx, cy + 0.58), r"\mathrm{O}", pos="center", size="small", color=color)

    # divider
    c.segment((3.5, 0.5), (3.5, 3.0), color="light", width=1.0)

    # left column: aldehyde
    c.text((1.75, 2.95), "aldehyde", pos="center", size="small", color="accent")
    vcarbonyl(1.55, 2.3, color="accent")
    c.label((1.2, 2.3), r"\mathrm{R}", pos="left", size="small", color="ink")
    c.label((1.9, 2.3), r"\mathrm{H}", pos="right", size="small", color="accent")
    c.text((1.75, 1.75), "a hydrogen on the carbon", pos="center", size="footnotesize", color="mutedtext")
    c.label((1.75, 1.25), r"\mathrm{H{-}CHO}", pos="center", size="small", color="ink")
    c.text((1.75, 1.0), "formaldehyde", pos="center", size="footnotesize", color="mutedtext")
    c.label((1.75, 0.6), r"\mathrm{OHC{-}CHOH{-}CH_2OH}", pos="center", size="footnotesize", color="ink")
    c.text((1.75, 0.35), "glyceraldehyde", pos="center", size="footnotesize", color="mutedtext")

    # right column: ketone
    c.text((5.3, 2.95), "ketone", pos="center", size="small", color="accent")
    vcarbonyl(5.3, 2.3, color="accent")
    c.label((4.95, 2.3), r"\mathrm{R}", pos="left", size="small", color="ink")
    c.label((5.65, 2.3), r"\mathrm{R'}", pos="right", size="small", color="ink")
    c.text((5.3, 1.75), "two carbons on the carbon", pos="center", size="footnotesize", color="mutedtext")
    c.label((5.3, 1.25), r"\mathrm{CH_3{-}CO{-}CH_3}", pos="center", size="small", color="ink")
    c.text((5.3, 1.0), "acetone", pos="center", size="footnotesize", color="mutedtext")
    c.label((5.3, 0.6), r"\mathrm{CH_2OH{-}CO{-}CH_2OH}", pos="center", size="footnotesize", color="ink")
    c.text((5.3, 0.35), "dihydroxyacetone", pos="center", size="footnotesize", color="mutedtext")
