"""F1, Chapter 15, fig:metabolic-mass. Resting power against body mass for the mammals, both axes logarithmic, from

a mouse to an elephant. The five animals fall close to one straight line of slope about three quarters, less steep
than the faint line of slope one beside it. Rates from Schmidt-Nielsen [schmidtnielsen1984]; law from Kleiber
[kleiber1932].
"""

from _f1_15 import CODE, logpos, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.5, 10.4
Y0, Y1 = 1.0, 5.2
LOX, HIX = 1e-2, 1e4
LOY, HIY = 1e-1, 1e4

ANIMALS = [
    ("mouse", 0.025, 0.2, 0.32),
    ("cat", 4.0, 10.0, 0.32),
    ("human", 70.0, 85.0, 0.32),
    ("cow", 500.0, 350.0, -0.42),
    ("elephant", 4000.0, 1700.0, 0.32),
]


def ax(v):
    return logpos(v, LOX, HIX, X0, X1)


def ay(v):
    return logpos(v, LOY, HIY, Y0, Y1)


@figure("f1-15-metabolic-mass", size=(w(0.9), 3.0), aspect="auto",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass in kilograms by powers of ten"
            " from a hundredth to ten thousand, marked at a mouse, a cat, a human, a cow and an elephant. The"
            " vertical axis is resting power in watts by powers of ten from a tenth to ten thousand. The five"
            " animals fall close to one straight line that climbs from the mouse at about 0.2 watts to the elephant"
            " at about 1700. A faint line of slope one, drawn from the mouse, climbs much more steeply. A label"
            " reads resting power rises as mass to about the power three quarters.")
def metabolic_mass(c):
    # Axes.
    c.segment((X0, Y0), (X1, Y0), color="muted", width=1.0, arrow="->")
    c.segment((X0, Y0), (X0, Y1 + 0.2), color="muted", width=1.0, arrow="->")
    for p in range(-2, 5):
        x = ax(10.0 ** p)
        c.tick((x, Y0), (0, -1), length=3.0, color="muted")
        c.label((x, Y0 - 0.14), rf"10^{{{p}}}", pos="below", size="footnotesize", color="mutedtext", tick=True)
    for p in range(-1, 5):
        y = ay(10.0 ** p)
        c.tick((X0, y), (-1, 0), length=3.0, color="muted")
        c.label((X0 - 0.14, y), rf"10^{{{p}}}", pos="left", size="footnotesize", color="mutedtext", tick=True)
    c.text(((X0 + X1) / 2, Y0 - 0.62), "body mass / kg", pos="below", size="footnotesize", color="mutedtext")
    c.text((X0 + 1.7, Y1 + 0.1), "resting power / W", pos="center", size="footnotesize", color="mutedtext")

    # Faint line of slope one, anchored at the mouse, for comparison.
    c.path([(ax(0.025), ay(0.2)), (ax(1250.0), ay(1e4))], color="muted", width=0.8, dash="dashed")
    c.text((ax(1250.0), ay(1e4) - 0.12), "slope 1", pos="below", size="footnotesize", color="mutedtext")

    # Kleiber line, slope three quarters: B = 3.4 M^0.75.
    c.path([(ax(1e-2), ay(3.4 * (1e-2) ** 0.75)), (ax(1e4), ay(3.4 * (1e4) ** 0.75))], color="ink", width=1.2)

    # The five animals.
    for name, m, b, dy in ANIMALS:
        c.point((ax(m), ay(b)), color="ink", r=2.6)
        c.text((ax(m), ay(b) + dy), name, pos="center", size="footnotesize")

    c.text((ax(55.0), ay(4.5)), "slope 3/4", pos="center", size="footnotesize")
