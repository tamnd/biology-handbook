"""F3, Chapter 15, fig:fatty-acid-ester. A fatty acid has two ends; three on a glycerol make a fat."""

from _f3_15 import carbonyl, fatty_tail, w
from bhb.figlib import figure

ALT = "Two drawings. On the left, one fatty acid: a long zigzag hydrocarbon chain with a carboxyl group drawn at the right end, labelled greasy chain that water pushes away and charged end that mixes with water. A second fatty acid below it has a kink in the chain labelled a cis double bond. On the right, a reaction: three fatty acids and one glycerol, a three-carbon alcohol with three O H groups, join through three ester bonds with three water molecules leaving, making a fat, a triglyceride; the arrow is labelled three acyl transfers, lose three waters, and the reverse arrow is labelled hydrolysis. A caption reads a fatty acid has two ends; three of them on a glycerol make a fat, joined by esters."


@figure("f3-15-fatty-acid-ester", size=(w(1.0), 3.0), aspect="auto", alt=ALT)
def fatty_acid_ester(c):
    # left: two fatty acids
    y1 = 4.4
    end = fatty_tail(c, (0.6, y1), length=1.9, n=7, amp=0.12, color="ink")
    carbonyl(c, end, up=0.35)
    c.label((end[0] + 0.28, end[1]), r"\mathrm{O\,H}", pos="center", size="scriptsize", color="accent")
    c.text((1.3, y1 + 0.55), "greasy chain, water pushes it away", pos="center", size="scriptsize", color="mutedtext")
    c.text((end[0] + 0.1, y1 - 0.55), "charged end, mixes with water", pos="center", size="scriptsize",
           color="mutedtext")
    y2 = 3.3
    end2 = fatty_tail(c, (0.6, y2), length=1.9, n=7, amp=0.12, color="ink", kink=3)
    carbonyl(c, end2, up=0.35)
    c.label((end2[0] + 0.28, end2[1]), r"\mathrm{O\,H}", pos="center", size="scriptsize", color="accent")
    c.text((1.6, y2 - 0.45), "a cis double bond", pos="center", size="scriptsize", color="accent")
    # right: the reaction to a fat
    xr = 4.5
    c.text((xr + 0.3, 4.6), "3 fatty acids + glycerol", pos="center", size="scriptsize", color="ink")
    for k in range(3):
        yy = 4.2 - 0.3 * k
        fatty_tail(c, (xr - 0.9, yy), length=0.8, n=4, amp=0.08, color="ink")
        c.circle((xr, yy), 0.08, color="accent", width=0.8)
    c.label((xr + 0.35, 3.9), r"\mathrm{glycerol:\ 3\ O\,H}", pos="center", size="scriptsize", color="accent")
    c.arrow((xr - 0.2, 2.7), (xr - 0.2, 2.1), color="ink", width=0.9)
    c.text((xr + 1.1, 2.4), "3 acyl transfers, lose 3 waters", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((xr + 0.2, 2.1), (xr + 0.2, 2.7), color="ink", width=0.9)
    c.text((xr + 0.9, 2.0), "hydrolysis", pos="center", size="scriptsize", color="mutedtext")
    # the fat
    for k in range(3):
        yy = 1.5 - 0.3 * k
        c.segment((xr - 0.3, yy), (xr, yy), color="accent", width=1.0)
        fatty_tail(c, (xr, yy), length=0.9, n=4, amp=0.08, color="ink")
    c.segment((xr - 0.3, 1.5), (xr - 0.3, 0.9), color="ink", width=0.9)
    c.text((xr + 0.6, 0.6), "a fat, a triglyceride", pos="center", size="scriptsize", color="ink")
    c.text((3.0, 0.3), "a fatty acid has two ends; three on a glycerol make a fat, joined by esters",
           pos="center", size="footnotesize", color="mutedtext")
