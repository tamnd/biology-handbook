"""F3, Chapter 11, fig:acetyl-coa. The acetyl group rides on coenzyme A as a thioester."""

from _f3_11 import CODE, carbonyl, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A molecule drawn left to right. On the left, an acetyl group CH3-C with a double-bonded oxygen. It is"
       " joined through a sulphur atom to a long chain drawn as a simplified ribbon ending in a labelled blob"
       " marked coenzyme A, CoA. The sulphur-to-carbonyl bond is ringed and labelled the thioester bond, the"
       " reactive handle. A note reads the acetyl group rides on coenzyme A as a thioester, ready to be handed"
       " off.")


@figure("f3-11-acetyl-coa", size=(w(0.92), 2.6), aspect="auto", alt=ALT)
def acetyl_coa(c):
    y = 1.9
    # the acetyl group
    c.label((0.6, y), r"\mathrm{CH_3}", pos="center", size="small", color="accent")
    c.segment((0.92, y), (1.18, y), color="accent", width=0.9)
    carbonyl(c, (1.3, y), color="accent")
    # the thioester bond to sulphur
    c.segment((1.42, y), (1.72, y), color="ink", width=0.9)
    c.label((1.88, y), r"\mathrm{S}", pos="center", size="small", color="ink")
    # ring and label the thioester bond
    c.circle((1.57, y), 0.28, color="muted", width=0.8)
    c.text((1.57, y - 0.55), "the thioester bond,", pos="center", size="scriptsize", color="mutedtext")
    c.text((1.57, y - 0.82), "the reactive handle", pos="center", size="scriptsize", color="mutedtext")
    # the ribbon to coenzyme A
    c.spline([(2.05, y), (2.6, y + 0.3), (3.2, y - 0.3), (3.8, y + 0.25), (4.3, y)], color="muted", width=1.2)
    c.circle((4.75, y), 0.4, color="ink", width=1.0, fill="light")
    c.label((4.75, y), r"\mathrm{CoA}", pos="center", size="scriptsize", color="ink")
    c.text((4.75, y - 0.6), "coenzyme A", pos="center", size="footnotesize", color="ink")

    c.text((2.6, 0.55), "the acetyl group rides on coenzyme A as a thioester, ready to be handed off",
           pos="center", size="footnotesize", color="ink")
