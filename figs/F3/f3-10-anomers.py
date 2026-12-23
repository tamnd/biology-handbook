"""F3, Chapter 10, fig:anomers. The two anomers differ only at carbon one and trade through the open carbonyl."""

from _f3_10 import CODE, double_bond, ring, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two six-membered sugar rings drawn side by side, each with the ring oxygen at the top right and carbon one to"
       " its right. On the left ring the new O H on carbon one points down below the ring, labelled alpha. On the"
       " right ring the new O H on carbon one points up above the ring, labelled beta. A double reaction arrow joins"
       " the two through a small drawing of the open-chain carbonyl in the middle, labelled open chain. A note reads"
       " the two anomers differ only at carbon one, the anomeric carbon, and they trade through the open carbonyl;"
       " this trade is mutarotation.")


@figure("f3-10-anomers", size=(w(0.9), 2.8), aspect="auto", alt=ALT)
def anomers(c):
    y = 1.75
    # left ring: alpha, the new O H points down
    v = ring(c, 1.0, y, r=0.55)
    c.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.segment(v["c1"], (v["c1"][0] + 0.05, v["c1"][1] - 0.32), color="ink", width=0.8)
    c.label((v["c1"][0] + 0.08, v["c1"][1] - 0.48), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    c.point(v["c1"], color="accent", r=1.7)
    c.text((1.0, y - 0.95), "alpha", pos="center", size="small", color="ink")

    # middle: the open-chain carbonyl the two trade through
    c.label((2.75, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    double_bond(c, (2.9, y), (3.14, y), offset=0.04, color="ink", width=0.8)
    c.label((3.26, y), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.text((3.0, y - 0.5), "open chain", pos="center", size="footnotesize", color="mutedtext")
    # double reaction arrows to each ring
    c.arrow((2.35, y + 0.06), (1.75, y + 0.06), color="ink", width=0.7)
    c.arrow((1.75, y - 0.06), (2.35, y - 0.06), color="ink", width=0.7)
    c.arrow((3.6, y + 0.06), (4.2, y + 0.06), color="ink", width=0.7)
    c.arrow((4.2, y - 0.06), (3.6, y - 0.06), color="ink", width=0.7)

    # right ring: beta, the new O H points up
    v = ring(c, 5.0, y, r=0.55)
    c.label(v["o"], r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    c.segment(v["c1"], (v["c1"][0] + 0.05, v["c1"][1] + 0.32), color="ink", width=0.8)
    c.label((v["c1"][0] + 0.08, v["c1"][1] + 0.48), r"\mathrm{OH}", pos="center", size="footnotesize", color="accent")
    c.point(v["c1"], color="accent", r=1.7)
    c.text((5.0, y - 0.95), "beta", pos="center", size="small", color="ink")

    # note
    c.text((3.0, 0.4), "the two anomers differ only at carbon one; the trade is mutarotation",
           pos="center", size="footnotesize", color="ink")
