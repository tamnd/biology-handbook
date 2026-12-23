"""F2, Chapter 12, fig:half-life-curve. A first-order decay crossing a half, a quarter, an eighth at equal steps."""

import math

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

TH = 1.0        # one half-life in plot units
K = math.log(2) / TH


def frac(t):
    return math.exp(-K * t)


@figure("f2-12-half-life-curve", size=(w(0.85), 2.9), aspect="auto",
        alt="A falling curve of concentration against time for a first-order reaction. The vertical axis is marked"
            " with the fractions one, one half, one quarter and one eighth of the starting concentration. Dotted"
            " lines drop from the curve to the time axis at these fractions. The gaps along the time axis between them"
            " are all equal, each marked one half-life. The curve never quite reaches zero. A note says every"
            " half-life cuts what remains in half.")
def half_life_curve(c):
    c.axes(0, 3.6, 0, 1.12, xlabel=r"\text{time}", ylabel=r"\text{fraction left}")
    c.function(frac, 0, 3.6, n=200, color="accent", width=1.4)
    labels = {1.0: "1", 0.5: r"\tfrac{1}{2}", 0.25: r"\tfrac{1}{4}", 0.125: r"\tfrac{1}{8}"}
    for f, lab in labels.items():
        t = 0.0 if f == 1.0 else -math.log(f) / K
        c.segment((0, f), (t, f), color="light", width=0.6, dash="dotted")
        c.segment((t, 0), (t, f), color="light", width=0.6, dash="dotted")
        c.label((-0.05, f), lab, pos="left", size="footnotesize", color="ink", tick=True)
    for i in range(3):
        c.text((i + 0.5, -0.1), "one half-life", pos="below", size="scriptsize", color="mutedtext")
    c.text((2.1, 0.85), "every half-life cuts what remains in half", pos="center", size="footnotesize",
           color="mutedtext")
