"""F4, Chapter 1, fig:tangled-cause. Why the windowsill test of warmth fails. The place sets both the warmth and the

light, so the two change together, and the growth you measure could flow down either path. The causes are tangled.
"""

from _f4_01 import CODE, box, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A diagram of tangled causes. On the left a box reads warmth and on the right a box reads growth, with a"
       " dashed arrow from warmth to growth marked the link you want to measure. Above them a third box reads the"
       " place, the windowsill or the cupboard. Two solid arrows run down from the place, one to warmth and one to a"
       " fourth box reading light, and a solid arrow runs from light to growth. Because the place sets both the"
       " warmth and the light, the warmth and the light change together, and the growth could flow down either path."
       " A caption reads warmth and light are tangled, so the test cannot tell them apart.")


@figure("f4-01-tangled-cause", size=(w(0.8), 3.0), aspect="equal", alt=ALT)
def tangled_cause(c):
    box(c, 2.0, 2.6, 1.1, 0.6)
    c.text((2.0, 2.6), "warmth", pos="center", size="footnotesize")
    box(c, 8.0, 2.6, 1.1, 0.6)
    c.text((8.0, 2.6), "growth", pos="center", size="footnotesize")
    box(c, 2.6, 7.4, 1.1, 0.6)
    c.text((2.6, 7.4), "the place", pos="center", size="footnotesize")
    box(c, 6.0, 5.2, 1.0, 0.6)
    c.text((6.0, 5.2), "light", pos="center", size="footnotesize")

    # the link you want to measure, not yet shown fair
    c.path([(3.2, 2.6), (6.8, 2.6)], color="mutedtext", width=1.0, dash="dashed", arrow="->")
    c.text((5.0, 2.0), "the link you want", pos="center", size="scriptsize", color="mutedtext")

    # the place drives both warmth and light
    c.path([(2.3, 6.7), (2.1, 3.4)], color="ink", width=1.0, arrow="->")
    c.path([(3.4, 7.0), (5.4, 5.7)], color="ink", width=1.0, arrow="->")
    # light has its own path to growth
    c.path([(6.6, 4.8), (7.5, 3.3)], color="ink", width=1.0, arrow="->")

    c.text((5.0, 0.5), "warmth and light are tangled", pos="center", size="footnotesize")
