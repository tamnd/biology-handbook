"""F3, Chapter 14, fig:ladder-of-life. The two common redox ladders of the cell: alcohol to acid, and alkene to alkane."""

from _f3_14 import CODE, arrow_label, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two rows. The top row shows a carbon climbing from an alcohol with an O H and two H, through an aldehyde"
       " double-bonded to O, to a carboxylic acid with a double-bonded O and an O H; the arrows are labelled minus"
       " two H, oxidation and plus O minus H, oxidation, and the oxidation level rises by two at each step. The"
       " bottom row shows an alkene, two carbons joined by a double bond, with a two-way arrow to an alkane with two"
       " added H; the forward arrow is labelled plus two H, reduction and the back arrow minus two H, oxidation.")


@figure("f3-14-ladder-of-life", size=(w(1), 2.7), aspect="auto", alt=ALT)
def ladder_of_life(c):
    # top row: alcohol -> aldehyde -> acid
    y = 2.0
    # alcohol
    c.label((0.7, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((0.7, y + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.segment((0.7, y + 0.14), (0.7, y + 0.28), color="ink", width=0.8)
    c.label((0.7, y - 0.4), r"\mathrm{H_2}", pos="center", size="scriptsize", color="accent")
    c.text((0.7, 0.98 + 1.0), "alcohol", pos="center", size="scriptsize", color="mutedtext")
    c.text((0.7, y - 0.65), "-1", pos="center", size="scriptsize", color="accent")
    arrow_label(c, 1.15, 2.05, y, "-2 H, oxidation", color="ink")
    # aldehyde
    c.label((2.45, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (2.45, y + 0.14), (2.45, y + 0.4), offset=0.035, color="ink", width=0.8)
    c.label((2.45, y + 0.52), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.text((2.45, y - 0.65), "+1", pos="center", size="scriptsize", color="accent")
    c.text((2.45, 1.98), "aldehyde", pos="center", size="scriptsize", color="mutedtext")
    arrow_label(c, 2.9, 3.8, y, "+O -H, oxidation", color="ink")
    # acid
    c.label((4.2, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (4.2, y + 0.14), (4.2, y + 0.4), offset=0.035, color="ink", width=0.8)
    c.label((4.2, y + 0.52), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.label((4.7, y), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.segment((4.36, y), (4.5, y), color="ink", width=0.8)
    c.text((4.3, y - 0.65), "+3", pos="center", size="scriptsize", color="accent")
    c.text((4.3, 1.98), "carboxylic acid", pos="center", size="scriptsize", color="mutedtext")

    # bottom row: alkene <-> alkane
    yb = 0.6
    c.label((1.1, yb), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((1.6, yb), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (1.26, yb), (1.44, yb), offset=0.045, color="ink", width=0.8)
    c.text((1.35, yb - 0.3), "alkene", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((2.0, yb + 0.08), (3.2, yb + 0.08), color="ink", width=0.8)
    c.text((2.6, yb + 0.24), "+2 H, reduction", pos="center", size="scriptsize", color="ink")
    c.arrow((3.2, yb - 0.08), (2.0, yb - 0.08), color="ink", width=0.8)
    c.text((2.6, yb - 0.3), "-2 H, oxidation", pos="center", size="scriptsize", color="ink")
    c.label((3.6, yb), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((4.1, yb), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.segment((3.76, yb), (3.94, yb), color="ink", width=0.8)
    c.label((3.6, yb + 0.32), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.label((4.1, yb + 0.32), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.text((3.85, yb - 0.3), "alkane", pos="center", size="scriptsize", color="mutedtext")
