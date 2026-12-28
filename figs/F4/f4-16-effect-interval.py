"""F4, Chapter 16, fig:effect-interval. A bare p value against an effect with its interval. On the left the p value

tells you only that the result crossed the line. On the right each effect is a point with a confidence interval, read
against the line of no effect: one real but small, one real and large, one that could be large but was not pinned.
"""

from _f4_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels compare a bare p value with an effect and its interval. The left panel, headed the p value"
       " by itself, shows one upright mark across a horizontal line, labelled p equals 0.03 and crossed the line, with a"
       " question mark above it and the words how big, how sure. The right panel, headed the effect and its"
       " interval, plots three results as points with horizontal bars against a vertical dotted line at no effect."
       " The first, a small effect close to the line with a narrow bar that does not touch it, is marked"
       " significant but small. The second, a large effect far from the line with a narrow bar, is marked"
       " significant and large. The third, a large effect whose wide bar stretches from well past the line back"
       " across it, is marked not significant but could be large. Above them stand the words how big and how sure.")

NOEFFECT = 1.4


def ivbar(c, y, lo, hi, label):
    """A result with its interval; the effect is in the middle of its interval."""
    c.segment((lo, y), (hi, y), color="ink", width=1.1)
    c.segment((lo, y - 0.1), (lo, y + 0.1), color="ink", width=1.1)
    c.segment((hi, y - 0.1), (hi, y + 0.1), color="ink", width=1.1)
    c.point(((lo + hi) / 2, y), r=2.0, color="accent")
    c.text((NOEFFECT + 0.12, y + 0.36), label, pos="right", color="mutedtext")


@figure("f4-16-effect-interval", size=(w(0.9), 3.3), panels=2, cols=2, ratios=(1, 1.45), aspect="auto", alt=ALT)
def effect_interval(left, right):
    left.caption = "the p value by itself"
    left.view(0.6, 3.4, 0.55, 4.4)                       # the height of the other panel
    left.segment((0.6, 1.9), (3.4, 1.9), color="mutedtext", width=0.8)
    left.segment((2.0, 1.65), (2.0, 2.15), color="ink", width=1.5)
    left.text((2.0, 2.2), "p = 0.03", pos="above")
    left.text((2.0, 1.6), "crossed the line", pos="below", color="mutedtext")
    left.text((2.0, 3.45), "?", pos="center", size="Large", color="accent")
    left.text((2.0, 4.4), "how big? how sure?", pos="center", color="accent")

    right.caption = "the effect and its interval"
    right.text((3.9, 4.4), "how big and how sure", pos="center", color="accent")
    right.segment((NOEFFECT, 0.55), (NOEFFECT, 4.0), color="mutedtext", width=0.9, dash="dotted")
    right.text((NOEFFECT, 0.5), "no effect", pos="below", color="mutedtext")
    ivbar(right, 3.3, 1.75, 2.45, "significant but small")
    ivbar(right, 2.15, 4.2, 5.2, "significant and large")
    ivbar(right, 1.0, 0.9, 6.4, "not significant but could be large")
