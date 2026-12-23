"""F3, Chapter 13, fig:opening-plate. The Maillard browning: an amine joins a sugar carbonyl to make an imine."""

from _f3_13 import CODE, aromatic_ring, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plate in two halves joined by an arrow. On the left, a toaster browns a slice of bread, and below it the"
       " chemistry of the browning: an amino acid brings an amine R-N H 2 with a lone pair, a curved arrow runs from"
       " the nitrogen to the carbonyl carbon of a sugar, water leaves, and a new carbon-to-nitrogen double bond"
       " forms, labelled an imine or Schiff base. On the right, flat aromatic rings drawn as the brown products and,"
       " below them, the bases of DNA, flat rings stacked in a line and paired across two backbones. A caption reads"
       " nitrogen joins a carbonyl to make an imine, and flat rings that carry nitrogen spell the code.")


@figure("f3-13-opening-plate", size=(w(1), 3.2), aspect="auto", alt=ALT)
def opening_plate(c):
    # toaster, top left
    yb = 2.5
    c.polygon([(0.5, yb - 0.35), (2.1, yb - 0.35), (2.1, yb + 0.35), (0.5, yb + 0.35)],
              color="muted", width=1.0, fill="light")
    c.polygon([(1.0, yb + 0.3), (1.5, yb + 0.3), (1.5, yb + 0.9), (1.25, yb + 1.05), (1.0, yb + 0.9)],
              color="accent", width=1.0)
    c.text((1.3, yb - 0.62), "bread browns", pos="center", size="scriptsize", color="mutedtext")

    # the chemistry of the browning, below
    y = 0.95
    c.label((0.55, y), r"\mathrm{R{-}NH_2}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (0.98, y + 0.12), 90, dist=0.08, color="accent")
    c.text((0.6, y - 0.4), "amino acid", pos="center", size="scriptsize", color="mutedtext")
    push(c, (1.05, y + 0.06), (1.35, y + 0.22), (1.68, y + 0.06), color="accent", width=0.8)
    c.label((1.78, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    carbonyl(c, (1.78, y + 0.05), up=0.34, color="ink", o_size="scriptsize")
    c.text((1.95, y - 0.4), "sugar", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((2.35, y), (3.05, y), color="ink", width=0.9)
    c.label((2.7, y + 0.28), r"\mathrm{-\,H_2O}", pos="center", size="scriptsize", color="mutedtext")
    c.label((3.25, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (3.4, y), (3.82, y), offset=0.045, color="accent", width=0.9)
    c.label((3.98, y), r"\mathrm{N{-}R}", pos="center", size="scriptsize", color="accent")
    c.text((3.65, y - 0.4), "an imine, a Schiff base", pos="center", size="scriptsize", color="accent")

    # the joining arrow
    c.spline([(4.6, 1.7), (5.1, 2.0), (5.6, 1.7)], color="ink", width=1.1, arrow="->")

    # right half: brown aromatic rings
    aromatic_ring(c, 6.7, 2.6, 0.4, color="accent", width=0.9)
    aromatic_ring(c, 7.6, 2.5, 0.4, color="accent", width=0.9)
    c.text((7.1, 1.95), "brown aromatic rings", pos="center", size="scriptsize", color="accent")

    # the bases of DNA: stacked and paired across two backbones
    c.path([(6.15, 0.45), (6.15, 1.55)], color="muted", width=1.2)
    c.path([(8.5, 0.45), (8.5, 1.55)], color="muted", width=1.2)
    for yy in (0.7, 1.05, 1.4):
        aromatic_ring(c, 6.8, yy, 0.15, color="ink", width=0.7, circle_frac=0.5)
        aromatic_ring(c, 7.8, yy, 0.12, color="ink", width=0.7, circle_frac=0.5)
        c.path([(6.98, yy), (7.65, yy)], color="muted", width=0.6, dash="dashed")
    c.text((7.3, 0.35), "the bases of DNA stack and pair", pos="center", size="scriptsize", color="ink")

    c.text((4.5, 0.06),
           "nitrogen joins a carbonyl to make an imine, and flat rings that carry nitrogen spell the code",
           pos="center", size="footnotesize", color="ink")
