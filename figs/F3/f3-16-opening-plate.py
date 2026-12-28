"""F3, Chapter 16, fig:f3-16-opening-plate. A vial of an unknown in the middle and the four charts that answer for it."""

from _f3_16 import column, four_charts, vial
from _f3_kit import CODE, Part, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-opening-plate", size=(5.29, 3.6),
        alt="A plate built around a small glass vial of colourless liquid at the centre, marked with a question"
            " mark and labelled an unknown. Four arrows run out to four charts. The first, how heavy, is a mass"
            " spectrum, a row of vertical lines on an axis marked mass over charge, with a short line far to the"
            " right ringed. The second, which groups, is an infrared spectrum, a trace that dips at a few places"
            " on an axis marked wavenumber, with the deepest sharp dip ringed and labelled C=O. The third, what"
            " skeleton, is a nuclear magnetic resonance spectrum, three groups of lines on an axis marked shift,"
            " with a quartet and a triplet ringed. The fourth, is it pure, is a thin column with three coloured"
            " bands, labelled a mixture, separated.")
def opening_plate(c):
    inch(c)
    for x, y, title, kind in ((0.93, 0.85, "how heavy?", "mass"), (4.35, 0.85, "which groups?", "light"), (0.93, -0.82, "what skeleton?", "signals"), (4.35, -0.82, "is it pure?", "column")):
        card(c, x - 0.93, y - 0.77, x + 0.93, y + 0.77)
        c.text((x, y + 0.64), title, pos="center", color="accent")
        if kind == "column":
            column(c, (x - 0.35, y - 0.6), 0.26, 1.05)
            lines(c, (x - 0.12, y - 0.07), "a mixture,|separated", pos="right", align="left", gap=0)
        else:
            four_charts(Part(c, (x, y - 0.02)), kind, 1.6, 0.92)
        s = 1 if x > 2 else -1
        q = 1 if y > 0 else -1
        c.arrow((2.65 + 0.36 * s, 0.26 * q), (2.65 + 0.74 * s, 0.5 * q), color="muted", width=1.2)
    c.label((4.46, 0.53), f("C=O"), pos="left", gap=0, color="accent")
    vial(c, (2.65, -0.02), 1.25)
    c.text((2.65, -0.62), "an unknown", pos="center")
