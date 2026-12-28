"""F2, Chapter 15, fig:bicarbonate-buffer. The twenty to one pair of blood, and how the lungs move it."""

from _f2_15 import CODE, gauge, w
from _f2_kit import lines
from bhb.figlib import figure, tint

UNIT = 1.5 / 24          # inches for one unit of concentration


@figure("f2-15-bicarbonate-buffer", size=(w(1), 2.8),
        alt="Two panels. The left panel shows the bicarbonate pair in blood: a tall bar for the base"
            " hydrogencarbonate at 24 units and a short bar for the acid dissolved carbon dioxide at 1.2 units, a"
            " ratio of 20 to 1, and below it the sum pH equals 6.1 plus the log of 20, which is 7.40. The right panel"
            " shows an upright pH scale from 6.8 to 8 with a pointer at 7.4. An upward arrow marked fast breathing,"
            " less carbon dioxide points to a higher pH; a downward arrow marked slow breathing, more carbon dioxide"
            " points to a lower pH. A note reads the lungs set the acid partner.")
def bicarbonate_buffer(c):
    for x, amount, name, words, fill in ((0.35, 24, r"\mathrm{HCO_3^-}", "the base", tint("water", 0.35)),
                                         (1.55, 1.2, r"\mathrm{CO_2}", "the acid", tint("energy", 0.35))):
        c.polygon([(x - 0.24, 0), (x + 0.24, 0), (x + 0.24, amount * UNIT), (x - 0.24, amount * UNIT)], fill=fill, width=1.0)
        c.text((x, amount * UNIT + 0.02), f"{amount:g}", pos="above")
        c.label((x, -0.05), name, pos="below")
        c.text((x, -0.24), words, pos="below")
    c.segment((-0.05, 0), (1.95, 0), width=1.1)
    lines(c, (1.45, 0.95), r"a ratio of\\20 to 1")
    c.label((0.95, -0.52), r"\mathrm{pH}=6.1+\log_{10}20=7.40", pos="below", color="accent")
    at = gauge(c, 2.85, 0, 1.6, 6.8, 8.0, (6.8, 7.4, 8), 7.4, wide=0.16)
    c.label((2.93, 1.62), r"\mathrm{pH}", pos="above")
    for k, words in ((1, r"fast breathing,\\less CO$_2$:\\the pH rises"), (-1, r"slow breathing,\\more CO$_2$:\\the pH falls")):
        c.arrow((3.28, at(7.4) + 0.1 * k), (3.28, at(7.4) + 0.72 * k), color="accent", width=1.8)
        lines(c, (3.38, at(7.4) + 0.42 * k), words, pos="right", align="left")
    c.text((3.45, -0.52), "the lungs set the acid partner", pos="below")
    c.path([(2.28, -0.3), (2.28, 1.7)], color="muted", width=0.8, dash="dotted")
