"""F4, Chapter 15, fig:summary. The chapter on one picture: choose the effect size, the level and the power, put
them through the rule of sixteen to get the sample size, and so land high on the power curve. Decide the size
before you start.
"""

from _f4_15 import CODE, power, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A method in three stages, left to right, joined by arrows. The first box reads choose the effect size, the"
       " level and the power. An arrow points to the middle box, which holds the rule n equals sixteen over delta"
       " squared. An arrow points to the right box, a small rising power curve with a dashed line at a power of zero"
       " point eight and a point sitting on the curve above it, marked enough units to catch the effect. A banner"
       " across the top reads decide the size before you start.")

DELTA = 0.5


@figure("f4-15-summary", size=(w(0.9), 2.9), aspect="auto", alt=ALT)
def summary(c):
    c.text((4.9, 4.6), "decide the size before you start", pos="center", size="footnotesize")

    # stage 1: the choices
    c.rounded_rect(0.3, 1.8, 3.1, 3.7, 0.1, color="mutedtext", width=1.0, fill=tint("ink", 0.97))
    c.text((1.7, 3.3), "choose", pos="center", size="scriptsize", color="mutedtext")
    c.text((1.7, 2.9), "the effect size,", pos="center", size="scriptsize")
    c.text((1.7, 2.55), "the level and", pos="center", size="scriptsize")
    c.text((1.7, 2.2), "the power", pos="center", size="scriptsize")

    c.path([(3.3, 2.75), (4.0, 2.75)], color="muted", width=1.1, arrow="->")

    # stage 2: the rule
    c.rounded_rect(4.1, 1.8, 6.1, 3.7, 0.1, color="mutedtext", width=1.0, fill=tint("accent", 0.9))
    c.label((5.1, 2.75), r"n = \frac{16}{\delta^2}", pos="center", size="footnotesize")

    c.path([(6.3, 2.75), (7.0, 2.75)], color="muted", width=1.1, arrow="->")

    # stage 3: the power curve reached
    x0, y0, xw, yh = 7.2, 1.8, 2.3, 1.9
    c.segment((x0, y0), (x0, y0 + yh), color="mutedtext", width=0.9)
    c.segment((x0, y0), (x0 + xw, y0), color="mutedtext", width=0.9)
    target = 0.80
    c.segment((x0, y0 + yh * target), (x0 + xw, y0 + yh * target), color="mutedtext", width=0.8, dash="dashed")
    pts = [(x0 + xw * (nn / 130), y0 + yh * power(2 + 128 * nn / 130, DELTA)) for nn in range(131)]
    c.curve(pts, color="accent", width=1.3)
    c.point((x0 + xw * 0.49, y0 + yh * target), color="ink", r=2.0)
    c.text((x0 + xw * 0.5, y0 + yh + 0.05), "enough units", pos="above", size="scriptsize", color="mutedtext")
    c.text((x0 + xw * 0.5, y0 - 0.1), "to catch it", pos="below", size="scriptsize", color="mutedtext")
