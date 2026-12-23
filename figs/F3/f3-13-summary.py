"""F3, Chapter 13, fig:summary. The chapter in one picture: the imine, the flat ring and the bases."""

from _f3_13 import CODE, aromatic_ring, carbonyl, double_bond, fused_bicyclic, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the imine: an amine adding to a carbonyl, water leaving, and a carbon-"
       "to-nitrogen double bond forming, labelled nitrogen adds and water leaves. The middle panel shows a flat"
       " hexagon with a circle inside for the shared ring of electrons, labelled a flat ring, aromatic and steady,"
       " with the note 4n plus 2 shared electrons. The right panel shows two flat bases paired across a ladder and"
       " stacked above another pair, labelled a purine pairs with a pyrimidine, and the flat rings stack.")


@figure("f3-13-summary", size=(w(0.97), 2.6), aspect="auto", alt=ALT)
def summary(c):
    # dividers
    c.path([(3.4, 0.5), (3.4, 2.3)], color="light", width=1.0)
    c.path([(6.4, 0.5), (6.4, 2.3)], color="light", width=1.0)

    # panel 1: the imine
    y = 1.6
    c.label((0.4, y), r"\mathrm{R{-}NH_2}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (0.82, y + 0.12), 90, dist=0.07, color="accent")
    push(c, (0.9, y + 0.06), (1.15, y + 0.2), (1.45, y + 0.06), color="accent", width=0.8)
    c.label((1.55, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    carbonyl(c, (1.55, y + 0.04), up=0.3, color="ink", o_size="scriptsize")
    c.arrow((1.9, y), (2.5, y), color="ink", width=0.8)
    c.label((2.2, y + 0.26), r"\mathrm{-\,H_2O}", pos="center", size="scriptsize", color="mutedtext")
    c.label((2.65, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (2.77, y), (3.05, y), offset=0.04, color="accent", width=0.9)
    c.label((3.18, y), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.text((1.9, 0.7), "nitrogen adds, water leaves", pos="center", size="scriptsize", color="ink")

    # panel 2: the flat ring
    aromatic_ring(c, 4.9, 1.6, 0.42, color="ink", width=0.9)
    c.text((4.9, 0.95), "a flat ring, aromatic and steady", pos="center", size="scriptsize", color="ink")
    c.label((4.9, 0.6), r"4n+2\ \mathrm{shared\ electrons}", pos="center", size="scriptsize", color="accent")

    # panel 3: the bases pair and stack
    c.path([(6.85, 0.7), (6.85, 2.2)], color="muted", width=1.2)
    c.path([(9.0, 0.7), (9.0, 2.2)], color="muted", width=1.2)
    for yy in (1.1, 1.75):
        fused_bicyclic(c, 7.1, yy, 0.14, color="ink", width=0.7)
        aromatic_ring(c, 8.6, yy, 0.13, color="ink", width=0.7, circle_frac=0.5)
        c.path([(7.5, yy), (8.35, yy)], color="muted", width=0.6, dash="dashed")
    c.text((7.9, 0.5), "a purine pairs with a pyrimidine, and the flat rings stack",
           pos="center", size="scriptsize", color="ink")
