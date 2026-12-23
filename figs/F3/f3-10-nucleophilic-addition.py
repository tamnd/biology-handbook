"""F3, Chapter 10, fig:nucleophilic-addition. The nucleophile adds to the carbon; the oxygen takes the pair."""

from _f3_10 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A nucleophilic addition drawn left to right in three stages. On the left, a carbonyl group: a flat carbon"
       " marked delta plus joined to an oxygen marked delta minus with two lone pairs. A nucleophile drawn as Nu with"
       " a lone pair approaches the carbon from above. Two curved arrows are drawn: one from the nucleophile lone pair"
       " to the carbon, and one from the carbon-to-oxygen double bond up onto the oxygen. In the middle, the product"
       " of the two arrows: a tetrahedral carbon now carrying the nucleophile and a single bond to an oxygen that has"
       " a full negative charge and three lone pairs, an alkoxide. On the right, after the oxygen takes a proton, the"
       " neutral product: the tetrahedral carbon carrying the nucleophile and an O H group. A note reads the"
       " nucleophile adds to the carbon; the oxygen takes the pair, then a proton.")


@figure("f3-10-nucleophilic-addition", size=(w(1), 3.0), aspect="auto", alt=ALT)
def nucleophilic_addition(c):
    y = 2.0
    # stage 1: the carbonyl with the nucleophile approaching
    cc, oo = carbonyl(c, 0.8, y, length=0.55, delta=True)
    c.label((0.65, y + 0.95), r"\mathrm{Nu}", pos="center", size="small", color="accent")
    lone_pair(c, (0.82, y + 0.8), -70, dist=0.13, color="accent")
    push(c, (0.78, y + 0.62), (0.86, y + 0.4), (0.8, y + 0.22))
    push(c, (1.12, y + 0.14), (1.28, y + 0.42), (1.42, y + 0.2))
    c.arrow((1.85, y), (2.45, y), color="ink", width=0.9)

    # stage 2: the alkoxide
    c.label((3.1, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((2.72, y - 0.32), r"\mathrm{Nu}", pos="center", size="footnotesize", color="accent")
    c.segment((2.98, y - 0.12), (2.82, y - 0.26), color="ink", width=0.8)
    c.segment((3.25, y), (3.6, y), color="ink", width=0.9)
    c.label((3.7, y), r"\mathrm{O}", pos="right", size="small", color="ink")
    c.label((3.98, y + 0.26), r"-", pos="center", size="footnotesize", color="accent")
    lone_pair(c, (3.85, y + 0.22), 90, dist=0.1, color="ink")
    lone_pair(c, (4.03, y), 0, dist=0.1, color="ink")
    lone_pair(c, (3.85, y - 0.22), -90, dist=0.1, color="ink")
    c.text((3.4, y - 0.62), "alkoxide", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((4.35, y), (4.95, y), color="ink", width=0.9)
    c.text((4.65, y + 0.26), "take a proton", pos="center", size="footnotesize", color="mutedtext")

    # stage 3: the neutral product
    c.label((5.6, y), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((5.22, y - 0.32), r"\mathrm{Nu}", pos="center", size="footnotesize", color="accent")
    c.segment((5.48, y - 0.12), (5.32, y - 0.26), color="ink", width=0.8)
    c.label((5.95, y), r"\mathrm{OH}", pos="right", size="small", color="ink")

    # note
    c.text((3.3, 0.72), "the nucleophile adds to the carbon;", pos="center", size="footnotesize", color="ink")
    c.text((3.3, 0.44), "the oxygen takes the pair, then a proton", pos="center", size="footnotesize",
           color="mutedtext")
