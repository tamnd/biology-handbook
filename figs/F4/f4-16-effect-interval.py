"""F4, Chapter 16, fig:effect-interval. A bare p value against an effect with its interval. On the left the p value

tells you only that the result crossed the line. On the right each effect is a point with a confidence interval, read
against the line of no effect: one real but small, one real and large, one that could be large but was not pinned.
"""

from _f4_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels compare a bare p value with an effect and its interval. The left panel, headed the p value"
       " alone, shows one upright mark on a horizontal line, labelled p equals 0.03 and crossed the line, with a"
       " question mark above it and the words how big, how sure. The right panel, headed the effect and its"
       " interval, plots three results as points with horizontal bars against a vertical dotted line at no effect."
       " The first, a small effect close to the line with a narrow bar that does not touch it, is marked"
       " significant but small. The second, a large effect far from the line with a narrow bar, is marked"
       " significant and large. The third, a large effect whose wide bar stretches from well past the line back"
       " across it, is marked not significant but could be large. Below them stand the words how big and how sure.")

SZ = "scriptsize"
NOEFFECT = 1.4


def ivbar(c, y, lo, hi, centre, label):
    c.segment((lo, y), (hi, y), color="ink", width=1.1)
    c.segment((lo, y - 0.1), (lo, y + 0.1), color="ink", width=1.1)
    c.segment((hi, y - 0.1), (hi, y + 0.1), color="ink", width=1.1)
    c.point((centre, y), r=2.0, color="accent")
    c.text((NOEFFECT + 0.12, y + 0.36), label, pos="right", size=SZ, color="mutedtext")


@figure("f4-16-effect-interval", size=(w(0.9), 3.3), panels=2, cols=2, aspect="auto", alt=ALT)
def effect_interval(left, right):
    left.caption = "the p value alone"
    left.segment((0.4, 2.1), (3.6, 2.1), color="mutedtext", width=0.8)
    left.segment((2.0, 2.1), (2.0, 2.45), color="ink", width=1.3)
    left.text((2.0, 1.95), "p = 0.03", pos="below", size="footnotesize")
    left.text((2.0, 2.5), "crossed the line", pos="above", size=SZ, color="mutedtext")
    left.text((2.0, 3.5), "?", pos="center", size="footnotesize", color="accent")
    left.text((2.0, 3.1), "how big? how sure?", pos="center", size=SZ, color="accent")

    right.caption = "the effect and its interval"
    right.segment((NOEFFECT, 0.6), (NOEFFECT, 4.0), color="mutedtext", width=0.9, dash="dotted")
    right.text((NOEFFECT, 0.55), "no effect", pos="below", size=SZ, color="mutedtext")
    ivbar(right, 3.4, 2.0, 2.8, 2.4, "significant but small")
    ivbar(right, 2.2, 3.6, 4.6, 4.1, "significant and large")
    ivbar(right, 1.0, 0.9, 5.2, 3.6, "not significant but could be large")
    right.text((3.3, -0.25), "how big and how sure", pos="center", size=SZ, color="mutedtext")
