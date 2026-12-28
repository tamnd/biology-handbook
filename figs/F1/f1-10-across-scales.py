"""F1, Chapter 10, fig:across-scales. Power for each kilogram against body mass, both axes logarithmic, from a shrew
to an elephant. The animals fall along a line that slopes down, the per-kilogram face of Kleiber's three-quarter law.
Rates from Schmidt-Nielsen [schmidtnielsen1984]; law from Kleiber [kleiber1932].
"""

from _f1_10 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure


MLO, MHI = 1.0e-3, 1.0e4        # body mass in kilograms
PLO, PHI = 0.1, 100.0           # power for each kilogram, W/kg
X0, X1 = 0.5, 4.2               # the axes, in inches
Y0, Y1 = 0.55, 2.4
XTICKS = [(1.0e-3, "1 g"), (1.0, "1 kg"), (1.0e3, "1 t")]
YTICKS = [(0.1, "0.1"), (1.0, "1"), (10.0, "10"), (100.0, "100")]
ANIMALS = [(0.002, 25.0, "shrew", "above right"), (0.025, 8.0, "mouse", "below left"),
           (70.0, 1.4, "human", "above right"), (4000.0, 0.4, "elephant", "below")]


@figure("f1-10-across-scales", size=(w(0.85), 2.5), aspect="equal",
        alt="A chart with both axes logarithmic. The horizontal axis is body mass from a few grams to a few"
            " tonnes, marked at a shrew, a mouse, a human and an elephant. The vertical axis is power for each"
            " kilogram, in watts per kilogram, from about one tenth to about thirty. The four animals lie close"
            " to a straight line that slopes downward from left to right: the shrew highest at about twenty-five"
            " watts a kilogram, then the mouse at about eight, the human at about one point four, and the"
            " elephant lowest at about four tenths. A label on the line reads power per kilogram falls as mass"
            " rises, roughly as mass to the power minus one quarter. The picture shows that a small animal burns"
            " far faster for its weight than a large one.")
def across_scales(c):
    # the unit of the canvas is one inch
    def X(m):
        return ladder_x(m, MLO, MHI, X0, X1)

    def Y(p):
        return ladder_x(p, PLO, PHI, Y0, Y1)

    c.segment((X0, Y0), (X1, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=1.0)
    for m, name in XTICKS:
        c.tick((X(m), Y0), (0, -1), length=4)
        c.text((X(m), Y0 - 0.17), "\\strut " + name, pos="center", size="footnotesize", color="mutedtext")
    for p, name in YTICKS:
        c.tick((X0, Y(p)), (-1, 0), length=4)
        c.text((X0 - 0.08, Y(p)), name, pos="left", size="footnotesize", color="mutedtext", gap=0)
    c.text(((X0 + X1) / 2, 0.14), "\\strut body mass", pos="center", size="footnotesize", color="mutedtext")
    c.text((X0 + 0.1, Y1 + 0.02), "power per kg (W/kg)", pos="right", size="footnotesize", color="mutedtext", gap=0)
    # the line of slope -1/4 that passes best through the four animals
    k = 1.0
    for m, p, _, _ in ANIMALS:
        k *= (p * m ** 0.25) ** (1 / len(ANIMALS))
    c.segment((X(MLO), Y(k * MLO ** -0.25)), (X(MHI), Y(k * MHI ** -0.25)), color="muted", width=1.1)
    c.text((X(0.9), Y(0.72)), "\\strut power per kg falls", pos="center", size="footnotesize")
    c.text((X(0.9), Y(0.72) - 0.18), "\\strut as mass to the $-1/4$", pos="center", size="footnotesize", color="mutedtext")
    for m, p, name, side in ANIMALS:
        c.point((X(m), Y(p)), color="ink", r=(3.0 if name == "human" else 2.2))
        c.text((X(m), Y(p)), name, pos=side, size="footnotesize")
