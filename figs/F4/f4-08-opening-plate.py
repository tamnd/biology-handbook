"""F4, Chapter 8, fig:opening-plate. Two kinds of spread over one scale. A wide, low curve for the spread of single

leaves, the standard deviation, which a larger sample does not shrink; and a narrow, tall curve for the spread of the
sample mean, the standard error, which shrinks as the sample grows.
"""

from _f4_08 import CODE, bell, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two bell-shaped curves drawn over the same horizontal scale of leaf length in centimetres, both centred on"
       " the same mark. The wide, low curve is labelled the spread of single leaves, and a note says this is the"
       " standard deviation and a larger sample does not shrink it. The narrow, tall curve is labelled the spread of"
       " the sample mean, and a note says this is the standard error and it shrinks as the sample grows. A bracket"
       " under the wide curve spans many centimetres, and a much shorter bracket under the narrow curve spans a small"
       " part of a centimetre. A caption reads one measures the leaves, the other measures how well you know their"
       " mean.")

CX = 5.0
BASE = 0.6


@figure("f4-08-opening-plate", size=(w(1.0), 2.8), aspect="auto", alt=ALT)
def opening_plate(c):
    c.segment((0.5, BASE), (9.5, BASE), color="mutedtext", width=1.0)        # the shared scale
    c.text((9.5, BASE - 0.05), "leaf length", pos="below", size="scriptsize", color="mutedtext")

    c.curve(bell(CX, 1.6, 1.7, base=BASE), color="ink", width=1.2)           # the wide, low curve
    c.text((2.0, BASE + 1.0), "single leaves", pos="left", size="footnotesize")
    c.text((2.0, BASE + 0.6), "standard deviation", pos="left", size="scriptsize", color="mutedtext")
    c.segment((CX - 1.7, BASE - 0.28), (CX + 1.7, BASE - 0.28), color="ink", width=0.8)
    c.segment((CX - 1.7, BASE - 0.18), (CX - 1.7, BASE - 0.38), color="ink", width=0.8)
    c.segment((CX + 1.7, BASE - 0.18), (CX + 1.7, BASE - 0.38), color="ink", width=0.8)

    c.curve(bell(CX, 3.0, 0.5, base=BASE), color="accent", width=1.3)        # the narrow, tall curve
    c.text((CX + 0.6, BASE + 2.7), "the sample mean", pos="right", size="footnotesize", color="accent")
    c.text((CX + 0.6, BASE + 2.3), "standard error", pos="right", size="scriptsize", color="mutedtext")

    c.segment((CX, BASE), (CX, BASE + 3.1), color="mutedtext", width=0.6, dash="dashed")
    c.text((5.0, 0.0), "one measures the leaves, the other measures how well you know their mean",
           pos="center", size="scriptsize", color="mutedtext")
