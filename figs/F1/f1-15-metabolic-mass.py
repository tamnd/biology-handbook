"""F1, Chapter 15, fig:metabolic-mass. Resting power against body mass for the mammals, both axes logarithmic, from
a mouse to an elephant. The five animals fall close to one straight line of slope about three quarters, less steep
than the faint line of slope one beside it. Rates from Schmidt-Nielsen [schmidtnielsen1984]; law from Kleiber
[kleiber1932].
"""

from _f1_15 import CODE, log_axes, logpos, w  # noqa: F401
from bhb.figlib import figure


# the places are in inches
XS, YS = range(-2, 5), range(-1, 5)
ANIMALS = [("mouse", 0.025, 0.2), ("cat", 4.0, 10.0), ("human", 70.0, 85.0), ("cow", 500.0, 350.0),
           ("elephant", 4000.0, 1700.0)]


def ax(v):
    return logpos(v, 10.0 ** XS[0], 10.0 ** XS[-1], 0.42, 4.45)


def ay(v):
    return logpos(v, 10.0 ** YS[0], 10.0 ** YS[-1], 0.52, 2.5)


@figure("f1-15-metabolic-mass", size=(w(0.9), 2.9), aspect="equal",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass in kilograms, by powers of"
            " ten from a hundredth to ten thousand, marked at a mouse, a cat, a human, a cow and an elephant."
            " The vertical axis is resting power in watts, by powers of ten from a tenth to ten thousand. The"
            " five animals fall close to one straight line that climbs from left to right: the mouse lowest at"
            " about 0.2 watts, then the cat at about 10, the human at about 85, the cow at about 350, and the"
            " elephant highest at about 1700. The line is less steep than a line of slope one, drawn faint for"
            " comparison, which would climb much faster. Labels on the two lines give their slopes, three"
            " quarters and one.")
def metabolic_mass(c):
    log_axes(c, ax, ay, XS, YS, "body mass / kg", "resting power / W")
    # the line of slope one through the mouse, for comparison
    c.segment((ax(0.025), ay(0.2)), (ax(1250.0), ay(1e4)), color="muted", width=0.8, dash="dashed")
    c.text((ax(60.0), ay(1600.0)), "\\strut slope 1", pos="left", size="footnotesize", color="mutedtext", gap=0)
    # the line of slope three quarters: B = 3.4 M^0.75
    c.segment((ax(1e-2), ay(3.4 * 1e-2 ** 0.75)), (ax(1e4), ay(3.4 * 1e4 ** 0.75)), color="ink", width=1.2)
    c.text((ax(0.5), ay(1.1)), "\\strut slope 3/4", pos="right", size="footnotesize", gap=0)
    for name, m, b in ANIMALS:
        c.point((ax(m), ay(b)), color="ink", r=2.6)
        if name == "mouse":
            c.text((ax(m), ay(b) + 0.2), "\\strut mouse", pos="center", size="footnotesize")
        else:
            c.text((ax(m) + 0.06, ay(b) - 0.14), "\\strut " + name, pos="right", size="footnotesize", gap=0)
