"""F3, Chapter 10, fig:glucose-ring. Six panels: glucose opens and shuts its own ring at its carbonyl."""

from _f3_10 import CODE, double_bond, push, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Six panels, left to right, following glucose as it opens and shuts its ring. Panel one: open-chain glucose, a"
       " vertical six-carbon chain with an aldehyde carbonyl at the top carbon, carbon one, and O H groups down the"
       " chain, with the O H on carbon five marked. Panel two: the chain folded so the oxygen of the carbon-five O H"
       " points at the carbon-one carbonyl carbon, with two curved arrows, one from that oxygen to the carbon and one"
       " from the carbon-to-oxygen double bond onto the oxygen. Panel three: the closed six-membered ring, with carbon"
       " one now carrying a new O H pointing up, labelled the beta form, and marked as a hemiacetal. Panel four: the"
       " ring opened again to the flat open-chain carbonyl at carbon one. Panel five: the ring closed the other way,"
       " with the new O H on carbon one pointing down, labelled the alpha form. Panel six: the alpha ring and the beta"
       " ring side by side with a trace of open chain between them, labelled a balance, about one-third alpha and"
       " two-thirds beta. A caption reads glucose closes its own ring at its carbonyl, and it can close two ways.")


@figure("f3-10-glucose-ring", size=(w(1), 2.4), panels=6, cols=6, alt=ALT)
def glucose_ring(cs):
    # panel 1: the open chain, carbonyl at the top carbon
    a = cs[0]
    a.label((0.6, 2.0), r"\mathrm{CHO}", pos="center", size="footnotesize", color="accent")
    a.segment((0.6, 1.78), (0.6, 0.45), color="ink", width=0.9)
    a.label((1.0, 1.45), r"\mathrm{OH}", pos="center", size="footnotesize", color="ink")
    a.label((1.0, 0.55), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    a.point((0.6, 0.55), color="accent", r=1.6)
    a.caption = "open chain"

    # panel 2: the chain folds, the C5 oxygen reaches the carbonyl carbon
    b = cs[1]
    b.label((0.5, 1.9), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    double_bond(b, (0.66, 1.9), (0.9, 1.9), offset=0.04, color="ink", width=0.8)
    b.label((1.02, 1.9), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    b.label((0.5, 0.5), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    push(b, (0.62, 0.68), (0.35, 1.3), (0.44, 1.76))
    push(b, (0.78, 2.04), (1.05, 2.25), (1.12, 2.0))
    b.caption = "fold"

    # panel 3: the ring closed one way, the beta form, a hemiacetal
    d = cs[2]
    v = ring(d, 0.7, 1.25, r=0.5)
    d.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    d.segment(v["c1"], (v["c1"][0] + 0.02, v["c1"][1] + 0.3), color="ink", width=0.8)
    d.label((v["c1"][0] + 0.04, v["c1"][1] + 0.46), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    d.point(v["c1"], color="accent", r=1.6)
    d.caption = "beta form"

    # panel 4: the ring opens again to the flat carbonyl
    e = cs[3]
    e.label((0.42, 1.25), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    double_bond(e, (0.58, 1.25), (0.82, 1.25), offset=0.04, color="accent", width=0.8)
    e.label((0.94, 1.25), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    e.segment((0.42, 1.1), (0.42, 0.5), color="ink", width=0.9)
    e.caption = "open again"

    # panel 5: the ring closed the other way, the alpha form
    f = cs[4]
    v = ring(f, 0.7, 1.25, r=0.5)
    f.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    f.segment(v["c1"], (v["c1"][0] + 0.02, v["c1"][1] - 0.3), color="ink", width=0.8)
    f.label((v["c1"][0] + 0.04, v["c1"][1] - 0.46), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    f.point(v["c1"], color="accent", r=1.6)
    f.caption = "alpha form"

    # panel 6: the two rings at balance, about one-third alpha and two-thirds beta
    g = cs[5]
    ring(g, 0.4, 1.45, r=0.3)
    g.text((0.4, 1.0), "alpha", pos="center", size="footnotesize", color="mutedtext")
    ring(g, 1.05, 1.45, r=0.3)
    g.text((1.05, 1.0), "beta", pos="center", size="footnotesize", color="mutedtext")
    g.arrow((0.68, 1.6), (0.78, 1.6), color="ink", width=0.6)
    g.arrow((0.78, 1.5), (0.68, 1.5), color="ink", width=0.6)
    g.text((0.72, 0.6), "1/3 : 2/3", pos="center", size="footnotesize", color="ink")
    g.caption = "balance"
