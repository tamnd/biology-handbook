"""F1, Chapter 15, fig:pace-of-life. Resting heart rate against body mass for the mammals, both axes logarithmic. The
heart slows as the animal grows, along a line of slope about minus one quarter. Because lifespan rises by the
matching quarter power, the beats of a life come out about the same at every size. Rates from Schmidt-Nielsen
[schmidtnielsen1984] and Levine [levine1997].
"""

from _f1_15 import CODE, log_axes, logpos, w  # noqa: F401
from bhb.figlib import figure


# the places are in inches
XS, YS = range(-2, 5), range(1, 4)
ANIMALS = [("mouse", 0.025, 600.0), ("cat", 4.0, 150.0), ("human", 70.0, 70.0), ("elephant", 4000.0, 30.0)]


def ax(v):
    return logpos(v, 10.0 ** XS[0], 10.0 ** XS[-1], 0.4, 4.1)


def ay(v):
    return logpos(v, 10.0 ** YS[0], 10.0 ** YS[-1], 0.52, 2.32)


@figure("f1-15-pace-of-life", size=(w(0.85), 2.75), aspect="equal",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass in kilograms by powers of"
            " ten, marked at a mouse, a cat, a human and an elephant. The vertical axis is resting heart rate in"
            " beats a minute, from about ten to about a thousand. The four animals fall along a straight line"
            " that slopes down from left to right: the mouse highest at about 600, the cat at about 150, the"
            " human at about 70, the elephant lowest at about 30. A label gives the slope of the line, minus one"
            " quarter. A note below the line reads beats in a life, about one thousand million at every size.")
def pace_of_life(c):
    log_axes(c, ax, ay, XS, YS, "body mass / kg", "resting heart rate / beats a minute")
    # the line of slope minus one quarter: f = 202.5 M^-0.25
    c.segment((ax(1e-2), ay(202.5 * 1e-2 ** -0.25)), (ax(1e4), ay(202.5 * 1e4 ** -0.25)), color="ink", width=1.2)
    c.text((ax(0.2), ay(430.0)), "\\strut slope $-1/4$", pos="right", size="footnotesize", gap=0)
    for name, m, r in ANIMALS:
        c.point((ax(m), ay(r)), color="ink", r=2.6)
        c.text((ax(m) + 0.05, ay(r) + 0.14), "\\strut " + name, pos="right", size="footnotesize", gap=0)
    for k, words in enumerate(("beats in a life:", "about one thousand million", "at every size")):
        c.text((0.6, 1.05 - 0.18 * k), "\\strut " + words, pos="right", size="footnotesize", color="mutedtext", gap=0)
