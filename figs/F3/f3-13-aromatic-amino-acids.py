"""F3, Chapter 13, fig:aromatic-amino-acids. Phenylalanine, tyrosine and tryptophan."""

from _f3_13 import CODE, aromatic_ring, fused_bicyclic, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three amino acid side chains in a row, each on a short stub from a backbone carbon. Phenylalanine: a six-"
       "membered benzene ring with a circle inside, joined by one carbon to the backbone. Tyrosine: the same"
       " benzene ring carrying an O H group at the far side, labelled a phenol. Tryptophan: a benzene ring fused to"
       " a five-membered ring that carries one nitrogen with an N H, labelled an indole. A note reads three amino"
       " acids carry an aromatic ring; the rings take up ultraviolet light near 280 nm.")


@figure("f3-13-aromatic-amino-acids", size=(w(0.95), 2.7), aspect="auto", alt=ALT)
def aromatic_amino_acids(c):
    yb = 1.9
    # phenylalanine
    c.segment((0.8, yb - 0.5), (0.8, yb - 0.1), color="ink", width=0.8)
    aromatic_ring(c, 0.8, yb + 0.35, 0.38, color="ink", width=0.9)
    c.text((0.8, yb - 0.75), "phenylalanine", pos="center", size="scriptsize", color="ink")

    # tyrosine
    c.segment((3.0, yb - 0.5), (3.0, yb - 0.1), color="ink", width=0.8)
    aromatic_ring(c, 3.0, yb + 0.35, 0.38, color="ink", width=0.9)
    c.segment((3.0, yb + 0.73), (3.0, yb + 0.95), color="ink", width=0.8)
    c.label((3.0, yb + 1.1), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    c.text((3.0, yb - 0.75), "tyrosine, a phenol", pos="center", size="scriptsize", color="ink")

    # tryptophan, an indole
    c.segment((5.0, yb - 0.5), (5.0, yb - 0.1), color="ink", width=0.8)
    fused_bicyclic(c, 5.1, yb + 0.35, 0.36, color="ink", width=0.9)
    c.label((6.3, yb + 0.1), r"\mathrm{N{-}H}", pos="center", size="scriptsize", color="accent")
    c.text((5.4, yb - 0.75), "tryptophan, an indole", pos="center", size="scriptsize", color="ink")

    c.text((3.2, 0.35), "three amino acids carry an aromatic ring; the rings take up ultraviolet light near 280 nm",
           pos="center", size="footnotesize", color="ink")
