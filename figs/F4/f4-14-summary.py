"""F4, Chapter 14, fig:summary. The chapter on one picture: plot first, then draw two numbers from the cloud, the
correlation for how tight and the line for how large, and keep the two warnings in view.
"""

from _f4_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the method. On the left a scatter plot of points climbing to the right, marked plot"
       " first. An arrow points right to two numbers drawn from the cloud: the correlation r equals nought point nine"
       " nine, marked how tight, and a straight line through the cloud with its slope b and intercept a, marked how"
       " large. Below the line two warning signs: one crossing out an arrow from the cloud to the word cause, marked"
       " correlation is not causation; the other showing the line running dashed off the edge of the box of points,"
       " marked do not read past the edge. A banner across the top reads two measurements, one line.")


@figure("f4-14-summary", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 5.9), "two measurements, one line", pos="center", size="footnotesize")

    # left: plot first
    for p in [(0.6, 3.3), (1.0, 3.7), (1.4, 4.0), (1.8, 4.4)]:
        c.point(p, color="ink", r=1.4)
    c.text((1.2, 3.0), "plot first", pos="below", size="scriptsize", color="mutedtext")
    c.arrow((2.3, 3.9), (3.1, 3.9), color="muted", width=1.0)

    # middle top: how tight
    c.text((4.5, 5.0), "how tight", pos="center", size="scriptsize", color="mutedtext")
    c.label((4.5, 4.4), r"r = 0.99", pos="center", size="footnotesize")

    # right: how large, a line through a small cloud
    c.segment((6.1, 3.2), (7.9, 4.4), color="accent", width=1.2)
    for p in [(6.3, 3.3), (6.9, 3.7), (7.5, 4.2)]:
        c.point(p, color="ink", r=1.2)
    c.label((7.1, 4.3), r"b", pos="above", size="scriptsize", color="mutedtext")
    c.label((6.0, 3.1), r"a", pos="left", size="scriptsize", color="mutedtext")
    c.text((7.0, 2.9), "how large", pos="below", size="scriptsize", color="mutedtext")

    c.segment((0.4, 2.3), (9.6, 2.3), color="light", width=0.8)

    # warning 1: correlation is not causation
    c.point((0.8, 1.4), color="ink", r=1.4)
    c.arrow((1.1, 1.4), (2.1, 1.4), color="muted", width=0.9)
    c.text((2.15, 1.4), "cause", pos="right", size="scriptsize", color="mutedtext")
    c.segment((1.3, 1.1), (1.9, 1.7), color="accent", width=1.3)
    c.text((1.8, 0.5), "correlation is not causation", pos="below", size="scriptsize", color="mutedtext")

    # warning 2: do not read past the edge
    c.rounded_rect(5.7, 0.9, 7.1, 1.9, 0.06, color="muted", width=0.8, fill=tint("ink", 0.97))
    for p in [(6.0, 1.2), (6.4, 1.4), (6.8, 1.6)]:
        c.point(p, color="ink", r=1.1)
    c.segment((6.0, 1.2), (7.0, 1.8), color="accent", width=1.1)
    c.segment((7.0, 1.8), (7.7, 2.22), color="accent", width=1.0, dash="dashed")
    c.text((7.2, 0.5), "do not read past the edge", pos="below", size="scriptsize", color="mutedtext")
