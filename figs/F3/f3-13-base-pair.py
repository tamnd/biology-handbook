"""F3, Chapter 13, fig:base-pair. Adenine with thymine by two hydrogen bonds; guanine with cytosine by three."""

from _f3_13 import CODE, aromatic_ring, fused_bicyclic, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two base pairs drawn one above the other, each a wide purine on the left joined to a narrow pyrimidine on"
       " the right by dashed lines for the hydrogen bonds. The top pair is adenine joined to thymine by two dashed"
       " lines, labelled two hydrogen bonds. The bottom pair is guanine joined to cytosine by three dashed lines,"
       " labelled three hydrogen bonds. A vertical dashed guide at each end shows that both pairs span the same"
       " width across the helix. A caption reads adenine pairs with thymine by two hydrogen bonds, guanine with"
       " cytosine by three, each a purine with a pyrimidine of the same width.")


@figure("f3-13-base-pair", size=(w(0.95), 3.0), aspect="auto", alt=ALT)
def base_pair(c):
    xl, xr = 1.1, 6.6          # the two width guides
    c.path([(xl, 0.6), (xl, 2.7)], color="light", width=1.0, dash="dashed")
    c.path([(xr, 0.6), (xr, 2.7)], color="light", width=1.0, dash="dashed")

    # top pair: A-T, two hydrogen bonds
    y = 2.1
    fused_bicyclic(c, xl + 0.5, y, 0.32, color="ink", width=0.9)
    aromatic_ring(c, xr - 0.6, y, 0.3, color="ink", width=0.9)
    for dy in (0.12, -0.12):
        c.path([(xl + 1.5, y + dy), (xr - 0.9, y + dy)], color="muted", width=0.7, dash="dashed")
    c.text((3.7, y + 0.48), "adenine", pos="center", size="scriptsize", color="ink")
    c.text((xr - 0.6, y + 0.52), "thymine", pos="center", size="scriptsize", color="ink")
    c.text((3.8, y - 0.5), "two hydrogen bonds", pos="center", size="scriptsize", color="accent")

    # bottom pair: G-C, three hydrogen bonds
    y = 1.0
    fused_bicyclic(c, xl + 0.5, y, 0.32, color="ink", width=0.9)
    aromatic_ring(c, xr - 0.6, y, 0.3, color="ink", width=0.9)
    for dy in (0.16, 0.0, -0.16):
        c.path([(xl + 1.5, y + dy), (xr - 0.9, y + dy)], color="muted", width=0.7, dash="dashed")
    c.text((3.7, y + 0.48), "guanine", pos="center", size="scriptsize", color="ink")
    c.text((xr - 0.6, y + 0.5), "cytosine", pos="center", size="scriptsize", color="ink")
    c.text((3.8, y - 0.5), "three hydrogen bonds", pos="center", size="scriptsize", color="accent")

    c.text((3.9, 0.25),
           "each pair sets a wide purine against a narrow pyrimidine of the same width",
           pos="center", size="footnotesize", color="ink")
