"""F1, Chapter 10, fig:across-scales. Power for each kilogram against body mass, both axes logarithmic, from a shrew

to an elephant. The animals fall along a line that slopes down, the per-kilogram face of Kleiber's three-quarter law.
Rates from Schmidt-Nielsen [schmidtnielsen1984]; law from Kleiber [kleiber1932].
"""

from _f1_10 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

MLO, MHI = 1.0e-3, 1.0e4        # body mass in kilograms
PLO, PHI = 0.1, 100.0           # power for each kilogram, W/kg
X0, X1 = 24, 92
Y0, Y1 = 10, 68

XTICKS = [(1.0e-3, "1 g"), (1.0, "1 kg"), (1.0e3, "1 t")]
YTICKS = [(0.1, "0.1"), (1.0, "1"), (10.0, "10"), (100.0, "100")]
ANIMALS = [
    (0.002, 25.0, "shrew", "above"),
    (0.025, 8.0, "mouse", "above"),
    (70.0, 1.4, "human", "above"),
    (4000.0, 0.4, "elephant", "below"),
]


@figure("f1-10-across-scales", size=(w(0.85), 2.4), aspect="auto",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass from one gram to one tonne. The"
            " vertical axis is power for each kilogram from one tenth to one hundred watts a kilogram. Four points"
            " fall along a straight downward line: a shrew high at about twenty-five, a mouse at about eight, a human"
            " at about one point four and drawn dark, and an elephant low at about four tenths. A label reads power"
            " per kilogram falls as mass rises, about as mass to the power minus one quarter. A small animal burns"
            " far faster for its weight than a large one.")
def across_scales(c):
    def X(m):
        return ladder_x(m, MLO, MHI, X0, X1)

    def Y(p):
        return ladder_x(p, PLO, PHI, Y0, Y1)

    # Axes.
    c.segment((X0, Y0), (X1, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=1.0)
    for m, name in XTICKS:
        x = X(m)
        c.tick((x, Y0), (0, -1), length=2.2)
        c.text((x, Y0 - 3), name, pos="below", size="footnotesize", color="mutedtext")
    for p, name in YTICKS:
        y = Y(p)
        c.tick((X0, y), (-1, 0), length=2.2)
        c.text((X0 - 3, y), name, pos="left", size="footnotesize", color="mutedtext")
    c.text(((X0 + X1) / 2, Y0 - 8.5), "body mass", pos="below", size="footnotesize", color="mutedtext")

    # The sloping line, from the shrew to the elephant.
    c.segment((X(0.002), Y(25.0)), (X(4000.0), Y(0.4)), color="muted", width=1.1)
    c.text((X(1.0), Y(0.9)), "power per kg falls", pos="above", size="footnotesize")
    c.text((X(1.0), Y(0.9) - 3.2), "as mass to the -1/4", pos="below", size="footnotesize", color="mutedtext")

    # The animals.
    for m, p, name, side in ANIMALS:
        dark = name == "human"
        c.point((X(m), Y(p)), color="ink", r=(3.0 if dark else 2.2))
        c.text((X(m), Y(p)), name, pos=side, size="footnotesize")
