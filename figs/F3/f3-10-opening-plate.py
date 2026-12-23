"""F3, Chapter 10, fig:opening-plate. The carbonyl group: poor carbon, rich oxygen, the hinge of the glucose ring."""

from _f3_10 import CODE, carbonyl, lone_pair, push, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A carbonyl group at the centre of the plate, a carbon joined to an oxygen by a double bond. The carbon carries"
       " a small delta plus sign and is coloured as electron-poor; the oxygen carries a small delta minus sign and two"
       " lone pairs and is coloured as electron-rich. A nucleophile, drawn with a lone pair, approaches the carbon from"
       " above, and a curved arrow runs from the nucleophile to the carbon. On the right a ring of glucose is drawn,"
       " with an arrow showing the ring opening at the carbonyl carbon and closing again. A caption reads the carbonyl"
       " group: a carbon poor in electrons, an oxygen rich in electrons, and the hinge on which the ring of glucose"
       " opens and shuts.")


@figure("f3-10-opening-plate", size=(w(1), 3.2), aspect="auto", alt=ALT)
def opening_plate(c):
    # the carbonyl group, left of centre
    cc, oo = carbonyl(c, 1.7, 2.2, length=0.6, delta=True)
    c.text((1.7, 1.55), "poor in electrons", pos="center", size="footnotesize", color="accent")
    c.text((2.9, 1.55), "rich in electrons", pos="center", size="footnotesize", color="ink")

    # the nucleophile approaching from above
    c.label((1.55, 3.15), r"\mathrm{Nu}", pos="center", size="small", color="accent")
    lone_pair(c, (1.72, 3.0), -70, dist=0.14, color="accent")
    push(c, (1.68, 2.82), (1.78, 2.6), (1.72, 2.42))

    # the ring of glucose on the right, opening and shutting at the carbonyl carbon
    v = ring(c, 5.4, 2.2, r=0.52)
    c.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.segment(v["c1"], (v["c1"][0] + 0.26, v["c1"][1] + 0.26), color="ink", width=0.8)
    c.label((v["c1"][0] + 0.42, v["c1"][1] + 0.3), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    c.point(v["c1"], color="accent", r=1.8)
    c.spline([(4.55, 2.95), (4.1, 2.2), (4.55, 1.45)], color="ink", width=0.9, arrow="<->")
    c.text((4.0, 2.2), "opens\nand shuts".replace("\n", " "), pos="center", size="footnotesize", color="mutedtext")

    # caption
    c.text((3.5, 0.72), "the carbonyl group: a carbon poor in electrons, an oxygen rich in electrons",
           pos="center", size="footnotesize", color="ink")
    c.text((3.5, 0.44), "the hinge on which the ring of glucose opens and shuts",
           pos="center", size="footnotesize", color="mutedtext")
