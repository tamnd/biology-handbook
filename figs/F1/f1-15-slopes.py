"""F1, Chapter 15, fig:slopes. The two candidate slopes: a three-quarter line and a two-thirds line that agree at a
small animal spread apart as the mass rises, until at whale size they differ by about a factor of three. Over the
range of one study the two lines sit almost on top of each other.
"""

from _f1_15 import CODE, log_axes, logpos, w  # noqa: F401
from bhb.figlib import figure


# the places are in inches
XS, YS = range(-2, 6), range(-1, 6)


def ax(v):
    return logpos(v, 10.0 ** XS[0], 10.0 ** XS[-1], 0.42, 3.75)


def ay(v):
    return logpos(v, 10.0 ** YS[0], 10.0 ** YS[-1], 0.52, 2.5)


@figure("f1-15-slopes", size=(w(0.85), 2.9), aspect="equal",
        alt="A chart with both axes logarithmic, body mass across and resting power up. Two straight lines"
            " start together at the left, at a small mass, and spread apart to the right as mass rises. The"
            " upper line, steeper, is marked slope three quarters, Kleiber and the network theory. The lower"
            " line, less steep, is marked slope two thirds, the surface rule. At the small-mass end the lines"
            " almost touch; at the large-mass end a gap opens between them, marked about three and a half times"
            " at the size of a whale.")
def slopes(c):
    log_axes(c, ax, ay, XS, YS, "body mass / kg", "resting power / W")

    def power(m, slope):
        # both lines go through the mouse
        return 0.2 * (m / 0.025) ** slope

    for slope, dash in ((3 / 4, None), (2 / 3, "dashed")):
        c.segment((ax(1e-2), ay(power(1e-2, slope))), (ax(1e5), ay(power(1e5, slope))), color="ink", width=1.2, dash=dash)
    c.point((ax(0.025), ay(0.2)), color="ink", r=2.4)
    c.text((ax(0.025) + 0.07, ay(0.2) + 0.21), "\\strut mouse", pos="center", size="footnotesize")
    c.text((ax(40.0), ay(6000.0)), "\\strut slope 3/4: Kleiber,", pos="left", size="footnotesize", gap=0)
    c.text((ax(40.0), ay(6000.0) - 0.18), "\\strut the network theory", pos="left", size="footnotesize", gap=0)
    c.text((ax(40.0), ay(14.0)), "\\strut slope 2/3:", pos="right", size="footnotesize", gap=0)
    c.text((ax(40.0), ay(14.0) - 0.18), "\\strut the surface rule", pos="right", size="footnotesize", gap=0)
    # the gap at the mass of a blue whale
    low, high = ay(power(1e5, 2 / 3)), ay(power(1e5, 3 / 4))
    c.segment((ax(1e5) + 0.06, low), (ax(1e5) + 0.06, high), color="accent", width=1.4)
    for k, words in enumerate(("at a whale", "about 3.5", "times apart")):
        c.text((ax(1e5) + 0.13, (low + high) / 2 + 0.18 * (1 - k)), "\\strut " + words, pos="right", size="footnotesize",
               color="mutedtext", gap=0)
