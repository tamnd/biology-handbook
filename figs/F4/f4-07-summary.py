"""F4, Chapter 7, fig:summary. The chapter on one picture: the deviation, the variance and the standard deviation in

three steps, then the two facts that the spread holds steady and that the coefficient of variation compares across
scales.
"""

from _f4_07 import CODE, axis, bars, elephant, mound, mouse, spread, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture that builds the standard deviation in three steps and then puts it to work. On the left, a"
       " small set of dots scatters around a centre line marked the mean. An arrow from one dot to the line is"
       " labelled deviation, x minus x-bar. A middle box shows the deviations squared and averaged, labelled"
       " variance, s squared, in square units. A right box takes the square root, labelled standard deviation, s,"
       " in the original units, drawn as a bracket one step each side of the mean on a small mound. Below, two"
       " notes: one reads the spread does not shrink as the sample grows, with two histograms of equal width; the"
       " other reads divide by the mean to compare across scales, the coefficient of variation, with a small mouse"
       " and elephant each tagged the same percent.")


W, H = w(0.85), 3.0


@figure("f4-07-summary", size=(W, H), alt=ALT)
def summary(c):
    c.view(0, W, 0, H)
    # step 1: the deviation
    y = 2.35
    c.segment((0.08, y), (1.28, y), color="ink", width=1.0)
    c.text((0.08, y - 0.12), "mean", pos="right", size="footnotesize", color="mutedtext", gap=0)
    for px, py in ((0.18, 0.2), (0.4, 0.09), (0.62, 0.42), (0.88, -0.13), (1.02, 0.16), (1.16, -0.28)):
        c.point((px, y + py), color="ink", r=1.8)
    c.path([(0.62, y + 0.39), (0.62, y + 0.01)], color="accent", width=1.1, arrow="->")
    c.text((0.68, 1.82), r"deviation $x - \bar{x}$", size="footnotesize")

    # step 2: the variance
    c.path([(1.42, y), (1.68, y)], color="muted", width=1.0, arrow="->")
    c.rounded_rect(1.76, y - 0.32, 2.76, y + 0.32, 0.06, color="muted", width=1.0, fill=tint("ink", 0.96))
    c.text((2.26, y + 0.12), r"$s^2$", size="normalsize")
    c.text((2.26, y - 0.13), "square units", size="footnotesize", color="mutedtext")
    c.text((2.26, 1.82), "variance", size="footnotesize")

    # step 3: the standard deviation, a bracket one step to each side of the mean of a small mound
    c.path([(2.84, y), (3.12, y)], color="muted", width=1.0, arrow="->")
    c.text((2.98, y + 0.14), r"$\sqrt{s^2}$", size="footnotesize", color="mutedtext")
    n, binw, cx = 9, 0.115, 3.8
    heights = mound(n, 0.42, 1.7)
    bars(c, cx - n * binw / 2, y - 0.32, heights, binw, fill=tint("ink", 0.86), gap=0.004)
    axis(c, cx - 0.56, cx + 0.56, y - 0.32)
    reach = spread(heights) * binw
    c.path([(cx - reach, y + 0.15), (cx - reach, y + 0.22), (cx + reach, y + 0.22), (cx + reach, y + 0.15)],
           color="accent", width=1.1)
    c.segment((cx, y - 0.32), (cx, y + 0.22), color="ink", width=0.9)
    c.text((cx - reach / 2, y + 0.34), "$s$", size="footnotesize", color="accent")
    c.text((cx + reach / 2, y + 0.34), "$s$", size="footnotesize", color="accent")
    c.text((3.76, 1.82), r"standard deviation $s$", size="footnotesize")
    c.text((3.76, 1.64), "original units", size="footnotesize", color="mutedtext")

    c.segment((0.08, 1.44), (W - 0.08, 1.44), color="muted", width=0.6, dash="dashed")

    # lower note 1: the spread does not shrink
    for x0, hs in ((0.12, [0.12, 0.2, 0.36, 0.16, 0.08]), (0.82, mound(10, 0.36, 2.1))):
        bars(c, x0, 0.9, hs, 0.55 / len(hs), fill=tint("ink", 0.86), gap=0.004)
        axis(c, x0 - 0.03, x0 + 0.58, 0.9)
    c.text((1.6, 1.17), "the spread does not shrink", pos="right", size="footnotesize")
    c.text((1.6, 1.0), "as the sample grows", pos="right", size="footnotesize")

    # lower note 2: the coefficient of variation
    mouse(c, 0.42, 0.37)
    elephant(c, 1.1, 0.49)
    for x in (0.4, 1.1):
        c.text((x, 0.19), r"12\%", size="footnotesize", color="accent")
    for j, line in enumerate(["divide by the mean", "to compare across scales:", "the coefficient of variation"]):
        c.text((1.6, 0.56 - 0.17 * j), line, pos="right", size="footnotesize")
