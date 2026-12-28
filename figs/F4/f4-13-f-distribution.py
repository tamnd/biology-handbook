"""F4, Chapter 13, fig:f-distribution. The F distribution for 3 and 16 degrees of freedom: a right-skewed curve
with its hump near nought point three and a long tail to the right. The right tail beyond the five in a hundred
value is shaded, and an arrow points off the scale to the observed F of 23.
"""

from _f4_13 import CODE, f_pdf, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A curve on axes of the F statistic against how often it falls, for 3 and 16 degrees of freedom. The"
       " curve starts at zero, rises fast to a hump near nought point three, then trails off in a long tail to"
       " the right, settling near zero by about five. A vertical mark stands at three point two four, the value"
       " that cuts off the top five in a hundred, and the small tail area beyond it is shaded. An arrow runs off"
       " the right of the scale beside a label reading observed F equals twenty-three, far out in the tail, where"
       " the area beyond is tiny.")

F = f_pdf(3, 16)
CRIT = 3.24
X1, YHI = 6.0, 0.8


@figure("f4-13-f-distribution", size=(w(0.85), 3.0), aspect="auto", alt=ALT)
def f_distribution(c):
    c.axes(0, X1, 0, YHI, xlabel="F", ylabel=r"\text{how often}", xticks=(0, 1, 2, 3, 4, 5, 6),
           yticks=())
    tail = [(CRIT + (X1 - CRIT) * i / 40, F(CRIT + (X1 - CRIT) * i / 40)) for i in range(41)]
    c.region(tail + [(X1, 0.0), (CRIT, 0.0)], color="accent")
    c.function(F, 1e-6, X1, n=240, color="accent", width=1.3)
    c.segment((CRIT, 0.0), (CRIT, F(CRIT)), color="mutedtext", width=0.9, dash="dashed")
    c.label((CRIT, F(CRIT)), r"\text{3.24}", pos="above", size="scriptsize", color="mutedtext")
    c.arrow((4.6, 0.2), (5.9, 0.2), color="ink", width=0.9)
    c.text((4.5, 0.22), "observed", pos="above right", size="scriptsize", color="mutedtext")
    c.text((4.5, 0.18), "F = 23", pos="below right", size="scriptsize", color="mutedtext")
