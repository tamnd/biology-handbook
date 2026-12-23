"""F3, Chapter 12, fig:aldol-strip. The aldol reaction in four numbered panels."""

from _f3_12 import CODE, carbonyl, double_bond, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four panels, left to right, with the steps numbered. Panel one: a base, drawn as B with a lone pair, lifts a"
       " hydrogen off the alpha carbon of a carbonyl compound, with a curved arrow from the alpha carbon-to-hydrogen"
       " bond to the base. Panel two: the enolate that results, its alpha carbon carrying a lone pair in the accent"
       " colour, with a second carbonyl compound drawn to the right, its carbonyl carbon marked delta plus; a curved"
       " arrow runs from the alpha carbon to that carbonyl carbon. Panel three: the new carbon-to-carbon bond drawn"
       " between the two carbons, and a second curved arrow lifting the acceptor carbon-to-oxygen double bond onto its"
       " oxygen, which now carries a negative charge, an alkoxide. Panel four: the neutral product, a chain with the"
       " first carbonyl kept at one end and a new O H group on the carbon two along, labelled a beta-hydroxy carbonyl;"
       " the new bond is ringed. A note reads the alpha carbon of one molecule joins to the carbonyl carbon of the"
       " other.")

PANELS = 4


@figure("f3-12-aldol-strip", size=(w(1), 2.6), panels=4, cols=4, alt=ALT)
def aldol_strip(cs):
    # panel 1: a base lifts the alpha hydrogen
    a = cs[0]
    a.text((0.1, 2.1), "1", pos="left", size="small", color="accent")
    a.label((0.55, 1.2), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    a.label((0.55, 1.5), r"\alpha", pos="center", size="footnotesize", color="accent")
    a.label((0.55, 0.78), r"\mathrm{H}", pos="center", size="footnotesize", color="accent")
    a.segment((0.55, 1.04), (0.55, 0.9), color="accent", width=0.8)
    a.segment((0.71, 1.2), (1.0, 1.2), color="ink", width=0.8)
    carbonyl(a, 1.15, 1.2, length=0.45)
    a.label((0.3, 0.65), r"\mathrm{B}", pos="center", size="footnotesize", color="accent")
    lone_pair(a, (0.4, 0.78), 150, dist=0.1, color="accent")
    push(a, (0.55, 0.88), (0.35, 0.95), (0.35, 0.78))
    a.caption = "lift the alpha H"

    # panel 2: the enolate meets a second carbonyl
    b = cs[1]
    b.text((0.1, 2.1), "2", pos="left", size="small", color="accent")
    b.label((0.5, 1.2), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    b.label((0.5, 1.5), r"\alpha", pos="center", size="footnotesize", color="accent")
    lone_pair(b, (0.5, 0.95), -90, dist=0.1, color="accent")
    b.segment((0.66, 1.2), (0.92, 1.2), color="ink", width=0.8)
    carbonyl(b, 1.05, 1.2, length=0.4)
    carbonyl(b, 1.05, 0.5, length=0.4, delta=True)
    push(b, (0.5, 0.9), (0.75, 0.6), (1.0, 0.55))
    b.caption = "the enolate adds"

    # panel 3: the new bond and the alkoxide
    d = cs[2]
    d.text((0.1, 2.1), "3", pos="left", size="small", color="accent")
    d.label((0.5, 1.4), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    d.segment((0.5, 1.26), (0.78, 0.9), color="accent", width=1.0)
    d.circle((0.63, 1.08), 0.16, color="accent", width=0.8)
    d.label((0.9, 0.8), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    d.segment((1.04, 0.84), (1.3, 0.96), color="ink", width=0.8)
    d.label((1.45, 1.0), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    d.label((1.45, 1.3), r"-", pos="center", size="footnotesize", color="accent")
    lone_pair(d, (1.45, 1.2), 90, dist=0.09, color="ink")
    push(d, (1.1, 0.82), (1.35, 0.78), (1.4, 0.9))
    d.text((0.95, 0.4), "alkoxide", pos="center", size="footnotesize", color="mutedtext")
    d.caption = "the oxygen takes the pair"

    # panel 4: the neutral beta-hydroxy carbonyl
    e = cs[3]
    e.text((0.1, 2.1), "4", pos="left", size="small", color="accent")
    carbonyl(e, 0.5, 1.4, length=0.4)
    e.segment((0.5, 1.26), (0.7, 1.0), color="ink", width=0.8)
    e.circle((0.6, 1.14), 0.14, color="accent", width=0.8)
    e.label((0.8, 0.9), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    e.segment((0.94, 0.9), (1.14, 0.9), color="ink", width=0.8)
    e.label((1.32, 0.92), r"\mathrm{OH}", pos="left", size="footnotesize", color="accent")
    e.text((0.9, 0.4), "beta-hydroxy carbonyl", pos="center", size="footnotesize", color="mutedtext")
    e.caption = "the product"
