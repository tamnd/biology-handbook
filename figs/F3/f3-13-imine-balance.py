"""F3, Chapter 13, fig:imine-balance. The imine beside the carbonyl, and the balance between them."""

from _f3_13 import CODE, double_bond, lone_pair, w  # noqa: F401
from bhb.figlib import figure

ALT = ("At the top, two groups side by side: a carbonyl group, a carbon double-bonded to an oxygen with two lone"
       " pairs, and an imine, a carbon double-bonded to a nitrogen that carries one lone pair and an R group. A note"
       " reads an imine is a carbonyl with a nitrogen in place of the oxygen. Below, a reaction drawn with a double"
       " reaction arrow for a balance: on the left a carbonyl group plus an amine R-N H 2, on the right an imine C"
       " double bond N-R plus water. The forward step is labelled lose water, the reverse labelled add water,"
       " hydrolysis. A caption reads the imine forms with the loss of water and breaks with its return.")


@figure("f3-13-imine-balance", size=(w(0.9), 2.7), aspect="auto", alt=ALT)
def imine_balance(c):
    # top comparison
    yt = 2.2
    # carbonyl
    c.label((1.0, yt), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (1.14, yt), (1.5, yt), offset=0.05, color="ink", width=0.9)
    c.label((1.66, yt), r"\mathrm{O}", pos="center", size="small", color="ink")
    lone_pair(c, (1.9, yt), 0, dist=0.1, color="ink")
    lone_pair(c, (1.66, yt + 0.22), 90, dist=0.1, color="ink")
    c.text((1.35, yt - 0.4), "carbonyl", pos="center", size="scriptsize", color="mutedtext")
    # imine
    c.label((3.6, yt), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (3.74, yt), (4.1, yt), offset=0.05, color="accent", width=0.9)
    c.label((4.3, yt), r"\mathrm{N{-}R}", pos="center", size="small", color="accent")
    lone_pair(c, (4.26, yt + 0.22), 90, dist=0.1, color="accent")
    c.text((3.95, yt - 0.4), "imine", pos="center", size="scriptsize", color="accent")
    c.text((2.8, yt + 0.5), "an imine is a carbonyl with a nitrogen in place of the oxygen",
           pos="center", size="scriptsize", color="ink")

    # bottom balance
    yb = 1.0
    c.label((0.8, yb), r"\mathrm{C{=}O}", pos="center", size="scriptsize", color="ink")
    c.label((1.7, yb), r"+\ \mathrm{R{-}NH_2}", pos="center", size="scriptsize", color="accent")
    # double reaction arrow
    c.arrow((2.7, yb + 0.07), (3.7, yb + 0.07), color="ink", width=0.8)
    c.arrow((3.7, yb - 0.07), (2.7, yb - 0.07), color="ink", width=0.8)
    c.text((3.2, yb + 0.35), "lose water", pos="center", size="scriptsize", color="mutedtext")
    c.text((3.2, yb - 0.4), "add water, hydrolysis", pos="center", size="scriptsize", color="mutedtext")
    c.label((4.5, yb), r"\mathrm{C{=}N{-}R}", pos="center", size="scriptsize", color="accent")
    c.label((5.6, yb), r"+\ \mathrm{H_2O}", pos="center", size="scriptsize", color="ink")

    c.text((3.1, 0.3), "the imine forms with the loss of water and breaks with its return",
           pos="center", size="footnotesize", color="ink")
