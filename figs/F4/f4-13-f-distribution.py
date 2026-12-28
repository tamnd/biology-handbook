"""F4, Chapter 13, fig:f-distribution. The F distribution for 3 and 16 degrees of freedom: a right-skewed curve
with its hump near nought point three and a long tail to the right. The right tail beyond the five in a hundred
value is shaded, and an arrow points off the scale to the observed F of 23.
"""

from _f4_13 import CODE, f_pdf, w  # noqa: F401
from _f4_page import area, page, plot
from bhb.figlib import figure

ALT = ("A curve on axes of the F statistic against how often it falls, for 3 and 16 degrees of freedom. The"
       " curve starts at zero, rises fast to a hump near nought point three, then trails off in a long tail to"
       " the right, settling near zero by about five. A vertical mark stands at three point two four, the value"
       " that cuts off the top five in a hundred, and the small tail area beyond it is shaded. An arrow runs off"
       " the right of the scale beside a label reading observed F equals twenty-three, far out in the tail, where"
       " the area beyond is tiny.")

F = f_pdf(3, 16)
CRIT = 3.24                # the value that cuts off the top five in a hundred
SIZE = (w(0.9), 2.9)


@figure("f4-13-f-distribution", size=SIZE, alt=ALT)
def f_distribution(c):
    wid, _ = page(c, *SIZE)
    f = plot(c, (0, 6), (0, 0.72), (0.12, 0.45, wid - 0.25, 2.45), xlabel="$F$", ylabel="how often",
             xticks=(0, 1, 2, 3, 4, 5, 6))
    c.region(area(f, F, CRIT, 6), k=0.6)
    c.curve(f.fn(F, 0, 6, 400), width=1.3)
    x, y = f(CRIT, 0)
    c.segment((x, y), (x, y + 0.4), width=1.0)
    c.text((x, y + 0.5), "3.24")
    c.text((x + 0.95, y + 0.36), "5 in 100 of the area", color="accent")
    c.segment((x + 0.62, y + 0.27), (x + 0.42, y + 0.04), color="accent", width=0.6)
    c.arrow((x + 0.55, y + 0.95), (wid - 0.1, y + 0.95))
    c.text((x + 0.55, y + 1.08), "observed F = 23", pos="right", gap=0)
