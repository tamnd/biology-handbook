"""F4, Chapter 11, fig:t-vs-normal. The t distribution against the normal. For few degrees of freedom the t curve
sits lower in the middle and carries more weight in the tails, so a larger t is needed to count as surprising.
"""

from _f4_11 import CODE, frame, normal_pdf, t_pdf, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three bell-shaped curves drawn on the same axes, centred on zero, with the horizontal axis marked t from"
       " about minus four to four. A solid dark curve is the normal bell, tallest in the middle and with the thinnest"
       " tails. A dashed curve for two degrees of freedom sits lower in the middle and has the fattest tails,"
       " reaching well above the normal curve out near plus and minus three. A dotted curve for eight degrees"
       " of freedom lies between the two, close to the normal in the middle but still a little fatter in the tails. An"
       " arrow marked fatter tails points to the curve for two degrees of freedom near three, where it is well above the"
       " normal curve. A key at the top left names the three lines.")

X0, X1 = -4.0, 4.0


@figure("f4-11-t-vs-normal", size=(w(0.9), 2.8), aspect="auto", alt=ALT)
def t_vs_normal(c):
    assert t_pdf(0, 2) < t_pdf(0, 8) < normal_pdf(0) and t_pdf(3, 2) > t_pdf(3, 8) > normal_pdf(3)
    frame(c, (X0, X1), (0, 0.42), xname="t", yname=r"\text{density}", xticks=(-4, -2, 0, 2, 4),
          yticks=(0, 0.1, 0.2, 0.3, 0.4))
    lines = ((normal_pdf, r"\text{normal}", dict(color="ink", width=1.4)),
             (lambda x: t_pdf(x, 8), r"8\ \text{df}", dict(color="ink", dash="dotted", width=1.2)),
             (lambda x: t_pdf(x, 2), r"2\ \text{df}", dict(color="accent", dash="dashed", width=1.2)))
    for k, (f, name, style) in enumerate(lines):
        c.function(f, X0, X1, **style)
        y = 0.39 - 0.04 * k
        c.segment((-3.75, y), (-3.15, y), **style)
        c.label((-3.1, y), name, pos="right")
    c.path([(3.2, 0.105), (3.0, t_pdf(3, 2) + 0.006)], color="mutedtext", width=0.8, arrow="->")
    c.text((3.2, 0.105), "fatter tails", pos="above", color="mutedtext")
