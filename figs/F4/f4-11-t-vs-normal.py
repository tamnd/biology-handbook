"""F4, Chapter 11, fig:t-vs-normal. The t distribution against the normal. For few degrees of freedom the t curve
sits lower in the middle and carries more weight in the tails, so a larger t is needed to count as surprising.
"""

from _f4_11 import CODE, normal_pdf, t_pdf, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three bell-shaped curves drawn on the same axes, centred on zero, with the horizontal axis marked t from"
       " about minus four to four. A solid dark curve is the normal bell, tallest in the middle and with the thinnest"
       " tails. A dashed curve for two degrees of freedom sits clearly lower in the middle and has the fattest tails,"
       " reaching well above the normal curve out near plus and minus three. A second dashed curve for eight degrees"
       " of freedom lies between the two, close to the normal in the middle but still a little fatter in the tails. An"
       " arrow in the tail region notes that the t curve puts more weight on large values, so a larger t is needed to"
       " count as surprising when the sample is small.")

X0, X1 = -4.0, 4.0


@figure("f4-11-t-vs-normal", size=(w(0.9), 2.7), aspect="auto", alt=ALT)
def t_vs_normal(c):
    c.axes(X0, X1, 0.0, 0.45, xlabel="t", ylabel=r"\text{density}",
           xticks=(-4, -2, 0, 2, 4), yticks=(0,))
    c.function(lambda x: t_pdf(x, 2), X0, X1, color="muted", dash="dashed", width=1.0)
    c.function(lambda x: t_pdf(x, 8), X0, X1, color="muted", dash="dotted", width=1.0)
    c.function(normal_pdf, X0, X1, color="ink", width=1.4)
    c.label((0.0, 0.41), r"\text{normal}", pos="above", size="scriptsize")
    c.label((1.75, 0.135), r"8\ \text{df}", pos="right", size="scriptsize", color="mutedtext")
    c.label((2.55, 0.055), r"2\ \text{df}", pos="right", size="scriptsize", color="mutedtext")
    c.path([(3.6, 0.12), (3.0, 0.035)], color="mutedtext", width=0.8, arrow="->")
    c.text((3.4, 0.17), "fatter tails", pos="center", size="scriptsize", color="mutedtext")
