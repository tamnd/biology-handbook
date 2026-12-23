"""F2, Chapter 4, fig:summary. The chapter in one line: electron pairs keep apart and set the shape; the shape and
the uneven sharing together set whether the molecule is polar."""

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure


@figure("f2-04-summary", size=(w(0.95), 1.9),
        alt="Three boxes joined by arrows. First box, electron pairs keep apart. Arrow to second box, the shape of"
            " the molecule. A second input, uneven sharing of electrons, also feeds the third box. Third box, a"
            " polar molecule, with a plus end and a minus end.")
def summary(c):
    def box(x, lines):
        c.rounded_rect(x - 1.1, -0.5, x + 1.1, 0.5, 0.12, color="ink", width=1.0)
        for i, line in enumerate(lines):
            c.text((x, 0.18 - 0.36 * i), line, pos="center")

    box(-3.3, ["electron pairs", "keep apart"])
    box(0.0, ["the shape", "of the molecule"])
    box(3.6, ["a polar", "molecule"])
    c.arrow((-2.1, 0.0), (-1.15, 0.0), color="accent", width=1.1)
    c.arrow((1.15, 0.0), (2.4, 0.0), color="accent", width=1.1)
    c.text((1.75, 1.5), "uneven sharing", pos="center")
    c.arrow((1.75, 1.2), (2.3, 0.55), color="accent", width=1.0)
