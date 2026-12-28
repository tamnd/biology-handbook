"""F1, Chapter 2, fig:across-scales. The trusted digits of a number shrink as the thing grows, from a molecule to the
living skin of the Earth.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


def molecule(c, x, y):
    c.segment((x, y), (x + 0.09, y + 0.06), width=0.9)
    c.circle((x, y), 0.055, fill="light", width=0.9)
    c.circle((x + 0.09, y + 0.06), 0.035, fill="white", width=0.9)


def cell(c, x, y):
    c.circle((x, y), 0.17, fill="light", width=1.0)
    c.circle((x + 0.04, y - 0.03), 0.06, fill="white", width=0.8)


def body(c, x, y):
    c.circle((x, y + 0.29), 0.09, fill="light", width=1.0)
    c.rounded_rect(x - 0.11, y - 0.12, x + 0.11, y + 0.18, 0.06, fill="light", width=1.0)
    for s in (-1, 1):
        c.segment((x + 0.15 * s, y + 0.14), (x + 0.18 * s, y - 0.12), width=1.0)
        c.segment((x + 0.05 * s, y - 0.12), (x + 0.06 * s, y - 0.4), width=1.0)


def earth(c, x, y):
    c.circle((x, y), 0.47, fill="white", width=1.0)
    lands = [[(-0.3, 0.3), (-0.05, 0.38), (0.0, 0.2), (-0.12, 0.08), (-0.22, 0.12), (-0.36, 0.14)],
             [(-0.12, 0.02), (0.05, -0.04), (0.02, -0.2), (-0.07, -0.38), (-0.12, -0.18)],
             [(0.16, 0.26), (0.32, 0.24), (0.4, 0.05), (0.33, -0.14), (0.26, -0.24), (0.2, -0.02), (0.13, 0.08)]]
    for land in lands:
        c.spline([(x + a, y + b) for a, b in land], closed=True, fill="light", color="muted", width=0.7)


@figure("f1-02-across-scales", size=(w(0.95), 2.2), aspect="equal",
        alt="Four things in a row, left to right, growing in size: a single molecule, one cell, a whole human"
            " body, and the living skin of the Earth. Under each is written how many significant figures its"
            " number is known to: the molecule's mass to many figures, the cell's size to about two figures, the"
            " body's cell count to one figure, and the Earth's biomass to less than one figure, a factor of two."
            " A wedge under the row, thinner towards the right, shows the trusted digits shrinking as the size"
            " grows.")
def across_scales(c):
    # the unit of the canvas is one inch
    xs = [0.45, 1.7, 2.95, 4.35]
    names = ["molecule", "cell", "body", "Earth"]
    figs = ["many figures", "about two", "one figure", "factor of two"]
    for draw, x, name, trust in zip((molecule, cell, body, earth), xs, names, figs):
        draw(c, x, 0.62)
        c.text((x, -0.1), "\\strut " + name, size="footnotesize")
        c.text((x, -0.27), "\\strut " + trust, size="footnotesize", color="accent")
    # the wedge of shrinking trusted digits, tall on the left and thin on the right
    c.region([(0.0, -0.52), (4.85, -0.52), (4.85, -0.57), (0.0, -0.86)], color="accent")
    c.text((0.0, -0.93), "\\strut digits trusted", pos="right", size="footnotesize", color="mutedtext", gap=0)
