"""F3, Chapter 13, fig:bases. The five bases: purines are the larger fused rings, pyrimidines the smaller single rings."""

from _f3_13 import CODE, aromatic_ring, fused_bicyclic, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Five flat bases in two groups. On the left, headed purines, two fused-ring systems with a circle in each"
       " ring: adenine, with an N H 2 group, and guanine, with an N H 2 group and a double-bonded oxygen. On the"
       " right, headed pyrimidines, three single six-membered rings with two nitrogens each: cytosine with an N H"
       " 2, thymine with two oxygens and a methyl group, and uracil like thymine but with no methyl. A note reads"
       " DNA uses A, G, C and T; RNA uses U in place of T. A caption reads purines are the larger fused rings;"
       " pyrimidines are the smaller single rings.")


@figure("f3-13-bases", size=(w(1), 3.0), aspect="auto", alt=ALT)
def bases(c):
    # purines, left
    c.text((1.9, 2.75), "purines", pos="center", size="footnotesize", color="accent")
    fused_bicyclic(c, 1.0, 1.95, 0.32, color="ink", width=0.9)
    c.label((1.0, 2.45), r"\mathrm{NH_2}", pos="center", size="scriptsize", color="accent")
    c.text((1.6, 1.4), "adenine (A)", pos="center", size="scriptsize", color="ink")
    fused_bicyclic(c, 3.0, 1.95, 0.32, color="ink", width=0.9)
    c.label((3.0, 2.45), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.label((4.2, 1.7), r"\mathrm{NH_2}", pos="center", size="scriptsize", color="accent")
    c.text((3.6, 1.4), "guanine (G)", pos="center", size="scriptsize", color="ink")

    # dividing line
    c.path([(5.0, 1.1), (5.0, 2.6)], color="light", width=1.0)

    # pyrimidines, right
    c.text((7.0, 2.75), "pyrimidines", pos="center", size="footnotesize", color="accent")
    for cx, name, subs in [(5.9, "cytosine (C)", "NH2"), (7.3, "thymine (T)", "2O+CH3"),
                           (8.7, "uracil (U)", "2O")]:
        aromatic_ring(c, cx, 1.95, 0.3, color="ink", width=0.9)
        c.label((cx - 0.2, 2.25), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
        c.label((cx - 0.2, 1.65), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
        if subs == "NH2":
            c.label((cx + 0.02, 2.45), r"\mathrm{NH_2}", pos="center", size="scriptsize", color="accent")
        else:
            c.label((cx + 0.42, 2.2), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
            c.label((cx + 0.02, 2.45), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
            if "CH3" in subs:
                c.label((cx + 0.42, 1.65), r"\mathrm{CH_3}", pos="center", size="scriptsize", color="ink")
        c.text((cx, 1.4), name, pos="center", size="scriptsize", color="ink")

    c.text((7.0, 0.95), "DNA uses A, G, C and T; RNA uses U in place of T", pos="center",
           size="scriptsize", color="mutedtext")
    c.text((4.5, 0.4), "purines are the larger fused rings; pyrimidines are the smaller single rings",
           pos="center", size="footnotesize", color="ink")
