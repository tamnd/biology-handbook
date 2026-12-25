"""F4, Chapter 7, fig:summary. The chapter on one picture: the deviation, the variance and the standard deviation in

three steps, then the two facts that the spread holds steady and that the coefficient of variation compares across
scales.
"""

from _f4_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture that builds the standard deviation in three steps and then puts it to work. On the left, a"
       " small set of dots scatters around a centre line marked the mean. An arrow from one dot to the line is"
       " labelled deviation, x minus x-bar. A middle box shows the deviations squared and averaged, labelled"
       " variance, s squared, in square units. A right box takes the square root, labelled standard deviation, s,"
       " in the original units, drawn as a bracket one step each side of the mean on a small mound. Below, two"
       " notes: one reads the spread does not shrink as the sample grows, with two histograms of equal width; the"
       " other reads divide by the mean to compare across scales, the coefficient of variation, with a small mouse"
       " and elephant each tagged the same percent.")


def box(c, cx, cy, hw, hh):
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.1, color="muted", width=1.0, fill=tint("ink", 0.96))


@figure("f4-07-summary", size=(w(0.7), 3.6), aspect="auto", alt=ALT)
def summary(c):
    # step 1: the deviation
    c.segment((0.5, 7.0), (2.4, 7.0), color="ink", width=1.0)
    c.text((1.45, 7.05), "mean", pos="above", size="scriptsize", color="mutedtext")
    for dx, dy in ((-0.6, 0.5), (-0.1, 0.8), (0.4, 0.4), (0.7, 0.7)):
        c.point((1.45 + dx, 7.0 + dy), color="ink", r=1.8)
    c.path([(1.55, 7.8), (1.55, 7.0)], color="accent", width=0.9, arrow="->")
    c.text((1.45, 6.5), r"deviation $x - \bar{x}$", pos="below", size="scriptsize")

    c.path([(2.7, 7.0), (3.4, 7.0)], color="muted", width=1.0, arrow="->")

    # step 2: the variance
    box(c, 4.4, 7.0, 0.9, 0.7)
    c.text((4.4, 7.2), r"$s^2$", pos="center", size="footnotesize")
    c.text((4.4, 6.75), "square units", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.4, 6.1), "variance", pos="below", size="scriptsize")

    c.path([(5.4, 7.0), (6.1, 7.0)], color="muted", width=1.0, arrow="->")
    c.text((5.75, 7.1), r"$\sqrt{\;}$", pos="above", size="scriptsize", color="mutedtext")

    # step 3: the standard deviation, a bracket on a small mound
    for k, h in enumerate([0.2, 0.5, 0.8, 0.5, 0.2]):
        c.segment((6.7 + k * 0.28, 6.6), (6.7 + k * 0.28, 6.6 + h), color="ink", width=2.2)
    c.path([(7.26, 7.6), (7.26, 7.75), (7.82, 7.75), (7.82, 7.6)], color="accent", width=0.9)
    c.text((7.54, 7.8), r"one $s$", pos="above", size="scriptsize", color="accent")
    c.text((7.26, 6.1), r"standard deviation $s$", pos="below", size="scriptsize")
    c.text((7.26, 5.7), "original units", pos="below", size="scriptsize", color="mutedtext")

    # lower note 1: spread does not shrink
    c.segment((0.5, 4.3), (8.3, 4.3), color="muted", width=0.6, dash="dashed")
    for x in (1.3, 3.0):
        for k, h in enumerate([0.2, 0.5, 0.9, 0.5, 0.2]):
            c.rounded_rect(x + k * 0.24, 2.6, x + k * 0.24 + 0.2, 2.6 + h, 0.02,
                           color="ink", width=0.7, fill=tint("ink", 0.88))
    c.text((4.6, 3.1), "the spread does not shrink as the sample grows",
           pos="right", size="scriptsize")

    # lower note 2: the coefficient of variation
    c.circle((1.2, 1.2), 0.12, color="ink", width=0.9)
    c.text((1.2, 0.75), r"12\%", pos="center", size="scriptsize", color="accent")
    c.circle((2.7, 1.2), 0.3, color="ink", width=0.9)
    c.text((2.7, 0.75), r"12\%", pos="center", size="scriptsize", color="accent")
    c.text((3.4, 1.3), r"divide by the mean to compare across scales,",
           pos="right", size="scriptsize")
    c.text((3.4, 0.9), "the coefficient of variation", pos="right", size="scriptsize")
