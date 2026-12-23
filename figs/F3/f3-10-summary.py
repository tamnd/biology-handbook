"""F3, Chapter 10, fig:summary. The chapter in one picture: the move, the two stages, and the ring of glucose."""

from _f3_10 import CODE, carbonyl, push, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the carbonyl group: a carbon marked delta plus joined to an oxygen marked"
       " delta minus, with a nucleophile adding to the carbon and an arrow onto the oxygen, labelled the nucleophile"
       " adds to the carbon. The middle panel shows the stages: a carbonyl, then a hemiacetal with one O H and one O"
       " R, then an acetal with two O R groups, labelled add one alcohol, then a second. The right panel shows the"
       " ring of glucose, a six-membered ring closed at the carbonyl, labelled a hemiacetal glucose makes from its own"
       " groups, with the alpha and beta anomers marked.")


@figure("f3-10-summary", size=(w(0.97), 3.0), aspect="auto", alt=ALT)
def summary(c):
    c.path([(4.0, 0.3), (4.0, 2.7)], color="light", width=0.8)
    c.path([(7.9, 0.3), (7.9, 2.7)], color="light", width=0.8)

    # panel A: the nucleophile adds to the carbon
    c.text((2.0, 2.5), "the move", pos="center", size="footnotesize", color="ink")
    carbonyl(c, 1.4, 1.7, length=0.5, delta=True)
    c.label((1.3, 2.45 - 0.1), r"\mathrm{Nu}", pos="center", size="footnotesize", color="accent")
    push(c, (1.35, 2.15), (1.45, 1.98), (1.4, 1.82))
    push(c, (1.62, 1.82), (1.8, 2.05), (1.9, 1.82))
    c.text((2.0, 0.75), "the nucleophile", pos="center", size="footnotesize", color="ink")
    c.text((2.0, 0.5), "adds to the carbon", pos="center", size="footnotesize", color="mutedtext")

    # panel B: the two stages
    c.text((5.95, 2.5), "two stages", pos="center", size="footnotesize", color="ink")
    c.label((5.95, 2.05), r"\mathrm{C{=}O}", pos="center", size="footnotesize", color="ink")
    c.arrow((5.95, 1.9), (5.95, 1.6), color="ink", width=0.7)
    c.label((6.9, 1.75), r"\mathrm{+ROH}", pos="center", size="footnotesize", color="accent")
    c.label((5.95, 1.45), r"\mathrm{RO{-}C{-}OH}", pos="center", size="footnotesize", color="ink")
    c.text((5.95, 1.25), "hemiacetal", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((5.95, 1.1), (5.95, 0.8), color="ink", width=0.7)
    c.label((6.95, 0.95), r"\mathrm{+R'OH}", pos="center", size="footnotesize", color="accent")
    c.label((5.95, 0.65), r"\mathrm{RO{-}C{-}OR'}", pos="center", size="footnotesize", color="ink")
    c.text((5.95, 0.45), "acetal", pos="center", size="footnotesize", color="accent")

    # panel C: the ring of glucose
    c.text((10.0, 2.5), "the ring of glucose", pos="center", size="footnotesize", color="ink")
    v = ring(c, 10.0, 1.6, r=0.5)
    c.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.point(v["c1"], color="accent", r=1.7)
    c.label((v["c1"][0] + 0.1, v["c1"][1] + 0.3), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    c.segment(v["c1"], (v["c1"][0] + 0.06, v["c1"][1] + 0.26), color="ink", width=0.7)
    c.text((10.0, 0.75), "a hemiacetal glucose makes", pos="center", size="footnotesize", color="ink")
    c.text((10.0, 0.5), "alpha and beta anomers", pos="center", size="footnotesize", color="mutedtext")
