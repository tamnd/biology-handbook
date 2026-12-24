"""F1, Chapter 12, fig:opening-plate. One bacterium doubles to the mass of the Earth in 132 steps on paper, about

44 hours, but a real flask runs out of food after about 40 doublings. Cell and Earth masses from Milo and Phillips
[milo2015].
"""

from _f1_12 import CODE, bacterium, earth, flask, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-12-opening-plate", size=(w(1), 2.7), aspect="auto",
        alt="On the left a single tiny bacterium, a small rod, labelled one cell, about one picogram. A row of"
            " arrows marked doubling leads right, each step twice the last, past growing clusters of dots. On the"
            " far right a globe labelled the mass of the Earth, about six times ten to the twenty-four kilograms. A"
            " large label between them reads 132 doublings, about 44 hours. Below, a conical flask holds a thin"
            " layer of liquid with a note that a real culture runs out of food at about forty doublings, far short"
            " of the Earth. The picture shows that doubling is so fast on paper that one bacterium would outweigh"
            " the Earth in under two days, and that food and room stop it long before.")
def opening_plate(c):
    # Top row: one cell, doubling to the Earth.
    bacterium(c, 1.3, 4.7, s=0.5)
    c.text((1.3, 4.0), "one cell", pos="below", size="footnotesize")
    c.text((1.3, 3.6), "~1 pg", pos="below", size="footnotesize", color="mutedtext")

    c.path([(2.6, 4.7), (9.8, 4.7)], color="muted", width=1.1, arrow="->", dash="dashed")
    c.text((6.2, 5.0), "doubling, every 20 min", pos="above", size="footnotesize", color="mutedtext")
    for i, x in enumerate((4.0, 5.6, 7.2, 8.8)):
        n = 2 ** (i + 1)
        r = 0.05 + 0.02 * i
        for k in range(min(n, 6)):
            c.point((x - 0.18 + 0.07 * k, 4.4 - 0.04 * (k % 2)), color="ink", r=1.1 + 6 * r)

    earth(c, 11.6, 4.7, s=0.75)
    c.text((11.6, 3.75), "mass of the Earth", pos="below", size="footnotesize")
    c.text((11.6, 3.35), "~6e24 kg", pos="below", size="footnotesize", color="mutedtext")

    # The headline number.
    c.text((6.4, 2.75), "132 doublings = about 44 hours", pos="center", size="footnotesize")

    # The limit below.
    flask(c, 2.0, 1.1, s=0.7, level=0.22)
    c.text((4.0, 1.5), "a real flask of food", pos="right", size="footnotesize")
    c.text((4.0, 1.1), "stops at about 40 doublings,", pos="right", size="footnotesize", color="mutedtext")
    c.text((4.0, 0.7), "far short of the Earth", pos="right", size="footnotesize", color="mutedtext")
