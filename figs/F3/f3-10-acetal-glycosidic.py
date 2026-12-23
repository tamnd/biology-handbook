"""F3, Chapter 10, fig:acetal-glycosidic. A hemiacetal plus a second alcohol gives an acetal; between sugars it is
the glycosidic bond."""

from _f3_10 import CODE, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two reactions, one above the other. The top reaction, left to right: a hemiacetal, a carbon carrying an O H"
       " and an O R, plus a second alcohol R prime O H, with a reaction arrow labelled lose water. The product on the"
       " right is an acetal, the carbon now carrying two groups from oxygen, O R and O R prime, and no O H, with water"
       " leaving. The bottom reaction shows the same step between two sugar rings: a glucose ring with an O H on its"
       " anomeric carbon, plus a second glucose ring offering one of its O H groups, joining through an oxygen to make"
       " a two-sugar molecule, labelled the glycosidic bond is an acetal. A note reads a hemiacetal plus a second"
       " alcohol, minus water, gives an acetal; between two sugars that acetal is the glycosidic bond.")


@figure("f3-10-acetal-glycosidic", size=(w(1), 3.0), aspect="auto", alt=ALT)
def acetal_glycosidic(c):
    # top reaction: hemiacetal + alcohol -> acetal, losing water
    yt = 2.45
    c.label((0.95, yt), r"\mathrm{RO{-}C{-}OH}", pos="center", size="small", color="ink")
    c.text((0.95, yt - 0.33), "hemiacetal", pos="center", size="footnotesize", color="mutedtext")
    c.label((2.2, yt), r"\mathrm{+\;R'OH}", pos="center", size="small", color="accent")
    c.arrow((2.95, yt), (3.75, yt), color="ink", width=0.8)
    c.label((3.35, yt + 0.26), r"\mathrm{-\,H_2O}", pos="center", size="footnotesize", color="accent")
    c.text((3.35, yt - 0.26), "lose water", pos="center", size="footnotesize", color="mutedtext")
    c.label((4.6, yt), r"\mathrm{RO{-}C{-}OR'}", pos="center", size="small", color="ink")
    c.text((4.6, yt - 0.33), "acetal", pos="center", size="footnotesize", color="accent")

    # bottom reaction: the same step between two sugar rings
    yb = 1.0
    v1 = ring(c, 0.7, yb, r=0.4)
    c.label(v1["c1"], r"\mathrm{OH}", pos="right", size="footnotesize", color="accent")
    c.label((1.6, yb), r"+", pos="center", size="small", color="ink")
    ring(c, 2.3, yb, r=0.4)
    c.arrow((2.95, yb), (3.6, yb), color="ink", width=0.8)
    c.label((3.27, yb + 0.26), r"\mathrm{-\,H_2O}", pos="center", size="footnotesize", color="accent")
    # the joined two-sugar molecule
    va = ring(c, 4.35, yb, r=0.4)
    vb = ring(c, 5.35, yb, r=0.4)
    c.label(((va["c1"][0] + vb["c5"][0]) / 2, yb + 0.02), r"\mathrm{O}", pos="center", size="footnotesize",
            color="accent")
    c.segment(va["c1"], vb["c5"], color="accent", width=0.8)
    c.text((4.85, yb - 0.6), "glycosidic bond, an acetal", pos="center", size="footnotesize", color="accent")

    # note
    c.text((3.0, 0.3), "hemiacetal plus a second alcohol, minus water, gives an acetal",
           pos="center", size="footnotesize", color="ink")
