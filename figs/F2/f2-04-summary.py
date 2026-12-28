"""F2, Chapter 4, fig:summary. The chapter in one line: electron pairs keep apart and set the shape; the shape and
the uneven sharing together set whether the molecule is polar."""

from _f2_04 import w
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-04-summary", size=(w(0.95), 1.3),
        alt="Three boxes joined by arrows. First box, electron pairs keep apart. An arrow to the second box, the"
            " shape of the molecule. A second input, uneven sharing of electrons, also feeds the third box. Third"
            " box, a polar molecule, with a plus end and a minus end.")
def summary(c):
    wide, pitch = 1.3, 1.85
    for i, words in enumerate((r"electron pairs\\keep apart", r"the shape\\of the molecule", r"a polar\\molecule")):
        x = i * pitch
        c.rounded_rect(x - wide / 2, -0.25, x + wide / 2, 0.25, 0.08, color="ink", width=1.0)
        lines(c, (x, 0.0), words)
        if i:
            c.arrow((x - pitch + wide / 2 + 0.04, 0.0), (x - wide / 2 - 0.04, 0.0), color="accent", width=1.1)
    c.label((2 * pitch - wide / 2 + 0.12, 0.0), r"\delta^+", pos="center")
    c.label((2 * pitch + wide / 2 - 0.12, 0.0), r"\delta^-", pos="center")
    c.text((2 * pitch, 0.68), "uneven sharing", pos="above")
    c.arrow((2 * pitch, 0.66), (2 * pitch, 0.29), color="accent", width=1.1)
