"""F3, Chapter 11, fig:f3-11-acyl-group. Take the OH off a carboxylic acid, and the acyl group with its open bond is
left."""

from _f3_11 import acyl
from _f3_kit import CODE, Mol, f, go, inch, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-acyl-group", size=(5.02, 1.9),
        alt="Three drawings in a row. On the left, acetic acid: a methyl group CH3 joined to a carbon that has a"
            " double bond up to an oxygen and a single bond to an O H group, labelled a carboxylic acid. A tint"
            " covers the carbon, its double-bonded oxygen and the chain, but not the O H. A rightward arrow leads"
            " to the middle drawing: the same group with the O H removed and an open bond, drawn dashed, where it"
            " was, labelled the acyl group, R-C double bond O. On the right, the acetyl group, with the chain"
            " drawn as CH3, labelled the acetyl group. A note reads take the O H off a carboxylic acid and the"
            " acyl group is left.")
def acyl_group(c):
    inch(c)
    b = 0.4
    m = acyl(c, (0.7, 0), "OH", b, chain="H3C")
    go(c, 1.42, 1.98, 0, over="take off|OH")
    for x, chain, name in ((2.75, "R", "the acyl group"), (4.35, "H3C", "the acetyl group")):
        m = Mol(c, (x, 0), f"C:C 0,0; O:O C 90 =; R1:{chain} C 210; C9 C 330 ~", b=b, width=1.2, hi="C~C9")
        m.patch("C O R1", "dna", k=0.8, r=0.11)
        c.text((x, -0.5), name, pos="center", color="accent")
    c.text((0.75, -0.5), "a carboxylic acid", pos="center")
    c.text((2.5, -0.85), "take the OH off a carboxylic acid and the acyl group is left", pos="center", color="muted")
