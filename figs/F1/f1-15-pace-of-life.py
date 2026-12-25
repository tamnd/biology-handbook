"""F1, Chapter 15, fig:pace-of-life. Resting heart rate against body mass for the mammals, both axes logarithmic. The

heart slows as the animal grows, along a line of slope about minus one quarter. Because lifespan rises by the
matching quarter power, the beats of a life come out about the same at every size. Rates from Schmidt-Nielsen
[schmidtnielsen1984] and Levine [levine1997].
"""

from _f1_15 import CODE, logpos, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.5, 8.2
Y0, Y1 = 1.0, 4.6
LOX, HIX = 1e-2, 1e4
LOY, HIY = 1e1, 1e3

ANIMALS = [
    ("mouse", 0.025, 600.0, 0.3),
    ("cat", 4.0, 150.0, 0.3),
    ("human", 70.0, 70.0, 0.3),
    ("elephant", 4000.0, 30.0, 0.3),
]


def ax(v):
    return logpos(v, LOX, HIX, X0, X1)


def ay(v):
    return logpos(v, LOY, HIY, Y0, Y1)


@figure("f1-15-pace-of-life", size=(w(0.85), 2.9), aspect="auto",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass in kilograms by powers of ten,"
            " marked at a mouse, a cat, a human and an elephant. The vertical axis is resting heart rate in beats a"
            " minute, from about ten to about a thousand. The four animals fall along a straight line that slopes"
            " down from the mouse at about 600 to the elephant at about 30. A label reads heart rate falls as mass"
            " to about minus one quarter. A note reads heart rate falls and lifespan rises by the same quarter"
            " power, so the beats of a life, about one thousand million, come out the same at every size.")
def pace_of_life(c):
    # Axes.
    c.segment((X0, Y0), (X1, Y0), color="muted", width=1.0, arrow="->")
    c.segment((X0, Y0), (X0, Y1 + 0.2), color="muted", width=1.0, arrow="->")
    for p in range(-2, 5):
        x = ax(10.0 ** p)
        c.tick((x, Y0), (0, -1), length=3.0, color="muted")
        c.label((x, Y0 - 0.14), rf"10^{{{p}}}", pos="below", size="footnotesize", color="mutedtext", tick=True)
    for p in range(1, 4):
        y = ay(10.0 ** p)
        c.tick((X0, y), (-1, 0), length=3.0, color="muted")
        c.label((X0 - 0.14, y), rf"10^{{{p}}}", pos="left", size="footnotesize", color="mutedtext", tick=True)
    c.text(((X0 + X1) / 2, Y0 - 0.6), "body mass / kg", pos="below", size="footnotesize", color="mutedtext")
    c.text((X0 + 2.0, Y1 + 0.1), "resting heart rate / beats a minute", pos="center", size="footnotesize",
           color="mutedtext")

    # The line, slope minus one quarter: f = 202.5 M^-0.25.
    def f(m):
        return 202.5 * m ** (-0.25)

    c.path([(ax(1e-2), ay(f(1e-2))), (ax(1e4), ay(f(1e4)))], color="ink", width=1.2)
    c.text((ax(2.0), ay(f(2.0)) + 0.35), "slope -1/4", pos="center", size="footnotesize")

    # The four animals.
    for name, m, r, dy in ANIMALS:
        c.point((ax(m), ay(r)), color="ink", r=2.6)
        c.text((ax(m), ay(r) + dy), name, pos="center", size="footnotesize")
