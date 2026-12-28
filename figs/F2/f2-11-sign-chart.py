"""F2, Chapter 11, fig:sign-chart. The four cases of the free energy change."""

from _f2_11 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

WIDE, HIGH = 1.62, 0.8


@figure("f2-11-sign-chart", size=(w(0.85), 2.5),
        alt="A two by two table. The columns are delta H negative, heat out, and delta H positive, heat in. The"
            " rows are delta S positive, entropy up, and delta S negative, entropy down. The top-left cell, delta H"
            " negative and delta S positive, reads spontaneous at every temperature. The bottom-right cell, delta H"
            " positive and delta S negative, reads spontaneous at no temperature. The top-right cell, delta H"
            " positive and delta S positive, reads spontaneous at high temperature, entropy wins. The bottom-left"
            " cell, delta H negative and delta S negative, reads spontaneous at low temperature, enthalpy wins.")
def sign_chart(c):
    cells = [((0, 1), r"spontaneous at\\every temperature", tint("plastid", 0.6)),
             ((1, 1), r"spontaneous at\\high temperature:\\entropy wins", tint("energy", 0.8)),
             ((0, 0), r"spontaneous at\\low temperature:\\enthalpy wins", tint("water", 0.75)),
             ((1, 0), r"spontaneous at\\no temperature", tint("ink", 0.85))]
    for (i, j), words, colour in cells:
        x, y = i * WIDE, j * HIGH
        c.polygon([(x, y), (x + WIDE, y), (x + WIDE, y + HIGH), (x, y + HIGH)], fill=colour, width=1.0)
        lines(c, (x + WIDE / 2, y + HIGH / 2), words)
    for i, words in enumerate((r"$\Delta H$ negative:\\heat out", r"$\Delta H$ positive:\\heat in")):
        lines(c, ((i + 0.5) * WIDE, 2 * HIGH + 0.04), words, pos="above")
    for j, words in enumerate((r"$\Delta S$ negative:\\entropy down", r"$\Delta S$ positive:\\entropy up")):
        lines(c, (-0.06, (j + 0.5) * HIGH), words, pos="left", align="right")
