"""A1, Chapter 4, fig:a1-04-pumping-rate (02-skeletons-and-glass-sponges.md). The water that three sponges pump, against their
volume: the fitted curves a V^b of Morganti and co-workers 2019 (ref morganti2019) over the measured sizes."""

import numpy as np

from _a1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure

FITS = [  # name, colour, dash, a (mL a minute at 1 cm3), b, smallest and largest volume in cm3
    ("Dysidea", "series1", "solid", 44.83, 0.50, 1.5, 148),
    ("Crambe", "series2", "dashed", 23.88, 0.77, 0.8, 25),
    ("Agelas", "series3", "dotted", 18.52, 0.46, 3, 440),
]
W, H = w(0.8), 3.05
X0, Y0, KX, KY = 0.93, 0.6, 1.03, 1.05
LEFT = X0 + KX * np.log10(0.5)       # the axis begins at 0.5, because the smallest Crambe had 0.8


@figure("a1-04-pumping-rate", size=(W, H), aspect="equal",
        alt="A plot in steps of ten: volume of the sponge up to 1,000 cubic centimetres across, water from 10 to 1,000"
            " millilitres a minute upwards. Three rising lines, Dysidea, Crambe and Agelas, all less steep than a dashed line"
            " marked twice the size, twice the water.")
def pumping_rate(c):
    c.view(0, W, 0, H)

    def p(v, q):
        return X0 + KX * np.log10(v), Y0 + KY * (np.log10(q) - 1)

    for d in range(4):
        x = X0 + KX * d
        c.segment((x, Y0), (x, Y0 + 2 * KY), color="light", width=0.5)
        c.text((x, Y0), ("1", "10", "100", "1,000")[d], pos="below", size="footnotesize", tick=True)
    for d in range(3):
        y = Y0 + KY * d
        c.segment((LEFT, y), (X0 + 3 * KX, y), color="light", width=0.5)
        c.text((LEFT, y), ("10", "100", "1,000")[d], pos="left", size="footnotesize", tick=True)
    c.path([(LEFT, Y0 + 2 * KY), (LEFT, Y0), (X0 + 3 * KX, Y0)], color="ink", width=0.8)
    c.segment(p(0.5, 32.5), p(1000 / 65, 1000), color="muted", width=1.0, dash="dashed")
    c.text((p(1000 / 65, 1000)[0] + 0.0, Y0 + 2 * KY + 0.13), "\\strut twice the size, twice the water", color="mutedtext")
    for name, colour, dash, a, b, lo, hi in FITS:
        v = np.array([lo, hi])
        c.path([p(x, a * x**b) for x in v], color=colour, width=1.5, dash=dash)
        for x in v:
            c.point(p(x, a * x**b), color=colour, r=1.8)
    c.text((p(148, 545)[0], p(148, 545)[1]), "\\textit{Dysidea}", pos="right", color="series1")
    c.text((p(25, 284)[0] - 0.02, p(25, 284)[1] + 0.13), "\\textit{Crambe}", pos="center", color="series2")
    c.text((p(440, 304)[0] - 0.05, p(440, 304)[1] - 0.17), "\\textit{Agelas}", pos="center", color="series3")
    c.text((X0 + 1.4 * KX, 0.18), "\\strut volume in cubic centimetres")
    c.text((0.02, H - 0.1), "\\strut millilitres a minute", pos="right", gap=0)
