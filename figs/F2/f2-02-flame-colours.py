"""F2, Chapter 2, fig:flame-colours. The bright lines of three metals on the scale of visible light. Each metal has
its own pattern of lines, the fingerprint of its energy levels. Wavelengths are the standard strong lines (flowers2019
and standard spectral tables). The line colours approximate the true colour of each wavelength.
"""

from _f2_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 390.0, 780.0
SPAN = 5.0

ROWS = [
    ("lithium", 2.4, [(671, "#C0392B")]),
    ("sodium", 1.6, [(589, "#B8860B")]),
    ("potassium", 0.8, [(404, "#6A0DAD"), (766, "#7B241C")]),
]


def X(nm):
    return (nm - LO) / (HI - LO) * SPAN


@figure("f2-02-flame-colours", size=(w(0.9), 2.5), aspect="auto",
        alt="A horizontal scale of visible light, from 400 nanometres on the left to 750 on the right. Three rows, one"
            " for each metal. Lithium has one line at 671 nanometres. Sodium has one strong line at 589 nanometres."
            " Potassium has two lines, one at 404 and one at 766 nanometres. Each line is drawn in a colour near its"
            " true colour and labelled with the wavelength, and each row is labelled with the metal.")
def flame_colours(c):
    for name, y, lines in ROWS:
        c.segment((X(LO), y), (X(HI), y), color="light", width=0.5)
        c.text((X(LO) - 0.1, y), name, pos="left", size="footnotesize", math=False)
        for nm, col in lines:
            c.segment((X(nm), y - 0.18), (X(nm), y + 0.18), color=col, width=2.2)
            c.text((X(nm), y + 0.2), str(nm), pos="above", size="footnotesize", color="mutedtext", math=False)
    # the wavelength axis
    c.segment((X(LO), 0.3), (X(HI), 0.3), color="ink", width=0.6)
    for nm in (400, 500, 600, 700):
        c.tick((X(nm), 0.3), (0, 1), length=4.0)
        c.text((X(nm), 0.3), str(nm), pos="below", size="footnotesize", tick=True, math=False)
    c.text((SPAN / 2, -0.2), "wavelength (nm)", pos="below", size="footnotesize", math=False)
