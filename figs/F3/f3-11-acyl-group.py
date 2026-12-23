"""F3, Chapter 11, fig:acyl-group. Take the OH off a carboxylic acid and the acyl group is left."""

from _f3_11 import CODE, carbonyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three drawings in a row. On the left, acetic acid: a methyl group CH3 joined to a carbon that has a double"
       " bond up to an oxygen and a single bond to an O H group, labelled a carboxylic acid. A dashed loop rings"
       " the carbon, its double-bonded oxygen and the chain, but not the O H. A rightward arrow leads to the middle"
       " drawing: the same group with the O H removed and an open bond where it was, labelled the acyl group, R-C"
       " double bond O. On the right, the acetyl group, with the chain drawn as CH3, labelled the acetyl group. A"
       " note reads take the O H off a carboxylic acid and the acyl group is left.")


def skeleton(c, x, left_label, right_label, color="ink", open_bond=False):
    """A carbonyl carbon at (x, y), with a left chain label and a right group (or an open bond)."""
    y = 2.0
    c.label((x - 0.5, y), left_label, pos="center", size="small", color=color)
    c.segment((x - 0.32, y), (x - 0.08, y), color=color, width=0.9)
    carbonyl(c, (x, y), color=color)
    if open_bond:
        c.segment((x + 0.08, y), (x + 0.42, y), color=color, width=0.9, dash="dashed")
    else:
        c.segment((x + 0.08, y), (x + 0.3, y), color=color, width=0.9)
        c.label((x + 0.55, y), right_label, pos="center", size="small", color=color)


@figure("f3-11-acyl-group", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def acyl_group(c):
    # acetic acid on the left, with the dashed loop around the acyl part
    skeleton(c, 1.1, r"\mathrm{CH_3}", r"\mathrm{OH}", color="ink")
    c.spline([(0.35, 2.0), (0.5, 2.55), (1.35, 2.7), (1.6, 2.2), (1.35, 1.55), (0.55, 1.6), (0.35, 2.0)],
             color="muted", width=0.8, dash="dashed", closed=True)
    c.text((1.0, 1.25), "a carboxylic acid", pos="center", size="footnotesize", color="ink")

    c.arrow((2.4, 2.0), (3.1, 2.0), color="ink", width=0.9)
    c.text((2.75, 2.25), "take off OH", pos="center", size="scriptsize", color="mutedtext")

    # the acyl group in the middle, R-CO- with an open bond
    skeleton(c, 4.0, r"\mathrm{R}", "", color="accent", open_bond=True)
    c.text((4.0, 1.25), "the acyl group", pos="center", size="footnotesize", color="accent")

    c.arrow((4.9, 2.0), (5.5, 2.0), color="ink", width=0.9)

    # the acetyl group on the right
    skeleton(c, 6.4, r"\mathrm{CH_3}", "", color="accent", open_bond=True)
    c.text((6.4, 1.25), "the acetyl group", pos="center", size="footnotesize", color="accent")

    c.text((3.5, 0.55), "take the OH off a carboxylic acid and the acyl group is left", pos="center",
           size="footnotesize", color="ink")
