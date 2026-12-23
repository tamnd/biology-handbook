"""F3, Chapter 13, fig:plp-transamination. The amino group rides on vitamin B6 from one acid to the other."""

from _f3_13 import CODE, aromatic_ring, carbonyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A cycle in two halves around a central flat ring of pyridoxal phosphate, drawn with its nitrogen and its"
       " aldehyde. On the left, an amino acid, a carbon carrying an N H 3 plus group and a carboxylate, comes in."
       " An arrow shows its amino group forming an imine with the aldehyde of the ring; the ring pulls electrons,"
       " and the amino acid leaves as a keto acid carrying a carbonyl in place of the amino group. The ring now"
       " carries the amino group, labelled pyridoxamine. On the right, the ring hands the amino group to a second"
       " keto acid, which leaves as a second amino acid, and the ring returns to its aldehyde. A caption reads the"
       " amino group rides on vitamin B6 from one acid to the other.")


@figure("f3-13-plp-transamination", size=(w(1), 3.1), aspect="auto", alt=ALT)
def plp_transamination(c):
    # central ring
    cx, cy = 4.7, 1.75
    aromatic_ring(c, cx, cy, 0.6, color="ink", width=0.9)
    c.label((cx, cy - 0.78), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.text((cx, cy + 0.02), "vitamin B6", pos="center", size="scriptsize", color="mutedtext")
    # aldehyde off the ring
    c.segment((cx + 0.6, cy + 0.3), (cx + 0.95, cy + 0.45), color="ink", width=0.8)
    carbonyl(c, (cx + 0.95, cy + 0.45), up=0.32, color="ink", o_size="scriptsize")
    c.label((cx + 1.12, cy + 0.42), r"\mathrm{H}", pos="center", size="scriptsize", color="ink")

    # left half: amino acid in, keto acid out
    c.label((0.9, 2.6), r"\mathrm{amino\ acid}", pos="center", size="scriptsize", color="accent")
    c.label((0.9, 2.25), r"\mathrm{R{-}CH(NH_3^+)COO^-}", pos="center", size="scriptsize", color="accent")
    c.spline([(2.2, 2.4), (3.3, 2.3), (4.0, 2.1)], color="accent", width=0.9, arrow="->")
    c.label((0.9, 0.95), r"\mathrm{keto\ acid}", pos="center", size="scriptsize", color="mutedtext")
    c.label((0.9, 0.6), r"\mathrm{R{-}CO{-}COO^-}", pos="center", size="scriptsize", color="mutedtext")
    c.spline([(4.0, 1.4), (3.3, 1.2), (2.2, 1.1)], color="muted", width=0.9, arrow="->")
    c.text((2.9, 1.72), "form an imine,\nthe ring pulls electrons".replace("\n", " "),
           pos="center", size="scriptsize", color="ink")

    # right half: hands group to a second keto acid
    c.label((8.5, 2.6), r"\mathrm{keto\ acid}", pos="center", size="scriptsize", color="mutedtext")
    c.label((8.5, 2.25), r"\mathrm{R'{-}CO{-}COO^-}", pos="center", size="scriptsize", color="mutedtext")
    c.spline([(5.4, 2.1), (6.3, 2.3), (7.3, 2.4)], color="muted", width=0.9, arrow="->")
    c.label((8.5, 0.95), r"\mathrm{amino\ acid}", pos="center", size="scriptsize", color="accent")
    c.label((8.5, 0.6), r"\mathrm{R'{-}CH(NH_3^+)COO^-}", pos="center", size="scriptsize", color="accent")
    c.spline([(7.3, 1.1), (6.3, 1.2), (5.4, 1.4)], color="accent", width=0.9, arrow="->")
    c.text((6.5, 1.72), "hand the group on,\nring returns".replace("\n", " "),
           pos="center", size="scriptsize", color="ink")
    c.text((cx, cy + 0.82), "pyridoxamine while it holds the group", pos="center", size="scriptsize",
           color="accent")

    c.text((4.7, 0.12), "the amino group rides on vitamin B6 from one acid to the other",
           pos="center", size="footnotesize", color="ink")
