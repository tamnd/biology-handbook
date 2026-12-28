"""F1, Chapter 12, fig:doublings-to-earth. The mass of a doubling clump of cells against the number of doublings,
on a logarithmic axis of mass. One cell reaches the mass of the Earth in 132 doublings, with familiar masses
marked along the climb. Cell and Earth masses from Milo and Phillips [milo2015].
"""

import math

from _f1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

NMAX = 132
MLO_LOG, MHI_LOG = -15.0, 25.0          # log10 of mass in kilograms

# (doublings, mass in kilograms, label, side, the shift of the label from its point)
MILESTONES = [
    (0, 1.0e-15, "one cell", "right", (6.0, 2.8)),
    (30, 1.0e-6, "a grain of sand", "above left", (0.0, 0.0)),
    (40, 1.0e-3, "a gram", "below right", (0.0, 0.0)),
    (56, 70.0, "a person", "above left", (0.0, 0.0)),
    (100, 1.0e15, "a mountain", "above left", (0.0, 0.0)),
    (132, 6.0e24, "the Earth", "above left", (0.0, 0.0)),
]


@figure("f1-12-doublings-to-earth", size=(w(0.9), 3.0), aspect="auto",
        alt="A chart with the number of doublings from zero to one hundred and thirty-two on the horizontal axis"
            " and the mass of the clump in kilograms on a logarithmic vertical axis, from ten to the minus fifteen"
            " up to ten to the twenty-five. A straight line climbs steadily from bottom left to top right. Points"
            " on the line are marked: one cell at zero doublings, a grain of sand at thirty, a gram at forty, a"
            " person at about fifty-six, a mountain at a hundred, and the Earth at a hundred and thirty-two. The"
            " straight climb on the logarithmic axis shows that each block of doublings multiplies the mass by the"
            " same factor.")
def doublings_to_earth(c):
    x0, x1 = 20, 92
    yb, yt = 8, 66

    def X(n):
        return x0 + (x1 - x0) * (n / NMAX)

    def Y(m):
        return yb + (yt - yb) * (math.log10(m) - MLO_LOG) / (MHI_LOG - MLO_LOG)

    # Axes.
    c.segment((x0, yb), (x1, yb), color="ink", width=1.0)
    c.segment((x0, yb), (x0, yt), color="ink", width=1.0)
    for n in (0, 40, 80, 132):
        c.tick((X(n), yb), (0, -1), length=2.2)
        c.text((X(n), yb - 3), str(n), pos="below", size="footnotesize", color="mutedtext")
    c.text(((x0 + x1) / 2, yb - 8.5), "doublings", pos="below", size="footnotesize", color="mutedtext")
    for e in (-15, -5, 5, 15, 25):
        c.tick((x0, Y(10.0 ** e)), (-1, 0), length=2.2)
        c.text((x0 - 1.2, Y(10.0 ** e)), f"10^{{{e}}}", pos="left", size="footnotesize", color="mutedtext", math=True)
    c.text((x0, yt + 2.5), "mass / kg", pos="above", size="footnotesize", color="mutedtext")

    # The straight climb on the logarithmic axis.
    c.segment((X(0), Y(1.0e-15)), (X(132), Y(6.0e24)), color="ink", width=1.2)

    for n, m, label, side, (dx, dy) in MILESTONES:
        dark = label in ("one cell", "the Earth")
        c.point((X(n), Y(m)), color="ink", r=(3.0 if dark else 2.2))
        c.text((X(n) + dx, Y(m) + dy), label, pos=side, size="footnotesize")
