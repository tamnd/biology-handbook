"""F1, Chapter 2, fig:across-scales. The trusted digits of a number shrink as the thing grows, from a molecule to the
living skin of the Earth.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-across-scales", size=(w(0.95), 2.8), aspect="auto",
        alt="Four things in a row, growing left to right: a single molecule, one cell, a human body, and the Earth."
            " Under each is how many significant figures its number is known to: the molecule to many figures, the"
            " cell to about two, the body count to one, and the living mass of the Earth to a factor of two, less"
            " than one figure. A wedge below the row narrows from left to right to show the trusted digits shrink.")
def across_scales(c):
    xs = [0.0, 3.3, 6.6, 9.9]
    names = ["molecule", "cell", "body", "Earth"]
    figs = ["many figures", "about two", "one figure", "factor of two"]
    radii = [0.18, 0.4, 0.7, 1.0]
    for x, name, fig, rad in zip(xs, names, figs, radii):
        c.circle((x, 1.6), rad, color="ink", fill="light")
        c.text((x, 0.55), name, pos="center", size="footnotesize")
        c.text((x, 0.2), fig, pos="center", size="footnotesize", color="accent")
    # the wedge of shrinking trusted digits, tall on the left and thin on the right
    c.region([(-0.4, -0.5), (10.3, -0.1), (10.3, -0.3), (-0.4, -1.1)], color="accent")
    c.text((-0.4, -0.8), "digits trusted", pos="left", size="footnotesize", color="muted")
    c.arrow((0.3, -0.8), (9.9, -0.3), color="muted", width=0.6)
