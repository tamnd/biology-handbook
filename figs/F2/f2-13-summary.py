"""F2, Chapter 13, fig:summary. The chapter in one picture: two equal rates, Q against K, the reply to a push."""

import math

from _f2_13 import CODE, beam, pan, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-13-summary", size=(w(0.95), 2.5), aspect="auto", panels=3, share=False,
        alt="Three panels. The left panel, two equal rates, shows a forward rate falling and a reverse rate rising to"
            " meet at a flat line, marked equilibrium. The middle panel, Q and K, shows a number line with a fixed"
            " mark K and a point Q sliding towards it from both sides. The right panel, the reply to a push, shows a"
            " balance beam with a hand pressing one pan and an arrow showing the beam shifting to reduce the push.")
def summary(c1, c2, c3):
    # panel 1: two equal rates
    c1.axes(0, 4.2, 0, 1.1, xlabel=r"\text{time}", ylabel=r"\text{rate}", xticks=(), yticks=())
    c1.function(lambda t: 0.5 + 0.5 * math.exp(-1.3 * t), 0, 2.4, n=90, color="accent", width=1.3)
    c1.function(lambda t: 0.5 - 0.5 * math.exp(-1.3 * t), 0, 2.4, n=90, color="ink", width=1.3)
    c1.segment((2.4, 0.5), (4.2, 0.5), color="accent", width=1.3)
    c1.text((2.1, 1.28), "two equal rates", pos="above", size="footnotesize", color="ink")
    c1.text((3.3, 0.62), "equilibrium", pos="above", size="footnotesize", color="mutedtext")
    # panel 2: Q against K
    c2.path([(0.4, 1.4), (4.0, 1.4)], color="ink", width=1.0, arrow="->")
    c2.label((4.0, 1.4), r"Q", pos="right", size="footnotesize", color="ink")
    c2.segment((2.2, 1.12), (2.2, 1.68), color="accent", width=1.2)
    c2.point((2.2, 1.4), color="accent", r=2.0)
    c2.label((2.2, 1.72), r"K", pos="above", size="footnotesize", color="accent")
    c2.arrow((1.1, 1.4), (1.9, 1.4), color="ink", width=0.8)
    c2.arrow((3.3, 1.4), (2.5, 1.4), color="ink", width=0.8)
    c2.text((2.2, 2.3), "Q and K", pos="above", size="footnotesize", color="ink")
    # panel 3: the reply to a push
    left, right = beam(c3, 2.2, 1.7, tilt=-0.4, half=1.2)
    pan(c3, left)
    pan(c3, right)
    c3.arrow((left[0], 2.9), (left[0], left[1] + 0.2), color="accent", width=0.9)
    c3.arrow((1.5, 0.5), (2.9, 0.5), color="ink", width=0.9)
    c3.text((2.2, 3.3), "the reply to a push", pos="above", size="footnotesize", color="ink")
    c3.text((2.2, 0.25), "shifts to reduce it", pos="below", size="footnotesize", color="mutedtext")
