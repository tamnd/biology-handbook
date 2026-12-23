"""F3, Chapter 13, fig:heterocycles. The common aromatic heterocycles; where the lone pair sits decides the base."""

from _f3_13 import CODE, aromatic_ring, fused_bicyclic, lone_pair, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Five flat ring skeletons in a row, each with a circle inside for the shared ring of electrons. Pyridine: a"
       " six-membered ring with one nitrogen, its lone pair drawn as two dots in the plane pointing out, labelled"
       " lone pair in the plane, a base. Pyrrole: a five-membered ring with one nitrogen carrying an N H, its lone"
       " pair drawn pointing into the ring, labelled lone pair in the ring, not a base. Imidazole: a five-membered"
       " ring with two nitrogens, one of each kind. Then the pyrimidine ring, a six-membered ring with two"
       " nitrogens, and the purine ring, the six-membered ring fused to a five-membered ring with four nitrogens in"
       " all. A caption reads a heterocycle is a ring with a different atom; where the nitrogen lone pair sits"
       " decides whether the ring is a base.")


@figure("f3-13-heterocycles", size=(w(1), 2.8), aspect="auto", alt=ALT)
def heterocycles(c):
    yb = 1.9
    # pyridine
    aromatic_ring(c, 0.9, yb, 0.34, color="ink", width=0.9)
    c.label((0.9, yb - 0.46), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (0.9, yb - 0.6), 270, dist=0.1, color="accent")
    c.text((0.9, yb - 0.95), "pyridine, a base", pos="center", size="scriptsize", color="ink")

    # pyrrole
    aromatic_ring(c, 2.5, yb, 0.32, n=5, color="ink", width=0.9)
    c.label((2.5, yb - 0.42), r"\mathrm{N{-}H}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (2.5, yb - 0.1), 270, dist=0.12, color="accent")
    c.text((2.5, yb - 0.95), "pyrrole, not a base", pos="center", size="scriptsize", color="ink")

    # imidazole
    aromatic_ring(c, 4.1, yb, 0.32, n=5, color="ink", width=0.9)
    c.label((3.78, yb - 0.24), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((4.1, yb - 0.42), r"\mathrm{N{-}H}", pos="center", size="scriptsize", color="accent")
    c.text((4.1, yb - 0.95), "imidazole", pos="center", size="scriptsize", color="ink")

    # pyrimidine
    aromatic_ring(c, 5.7, yb, 0.34, color="ink", width=0.9)
    c.label((5.47, yb + 0.32), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((5.47, yb - 0.32), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.text((5.7, yb - 0.95), "pyrimidine ring", pos="center", size="scriptsize", color="ink")

    # purine
    fused_bicyclic(c, 7.2, yb, 0.32, color="ink", width=0.9)
    c.label((7.0, yb + 0.3), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((7.0, yb - 0.3), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((8.1, yb + 0.26), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((8.1, yb - 0.26), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.text((7.6, yb - 0.95), "purine ring", pos="center", size="scriptsize", color="ink")

    c.text((4.0, 0.3),
           "a heterocycle is a ring with a different atom; where the lone pair sits decides whether it is a base",
           pos="center", size="footnotesize", color="ink")
