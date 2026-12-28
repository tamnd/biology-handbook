"""F2, Chapter 9, fig:air-column. The air as a column that thins with height, beside a scale in kilometres. The
pressure falls fast low down and slower high up; the share of oxygen stays one fifth all the way."""

from _f2_09 import CODE, column, w
from _f2_kit import lines
from bhb.figlib import figure

KM = 0.32      # inches for a kilometre
HEIGHTS = [
    (0.0, r"sea level:\\100 kPa, one fifth $\mathrm{O_2}$"),
    (3.0, r"3 km:\\70 kPa, one fifth $\mathrm{O_2}$"),
    (5.5, r"5.5 km:\\50 kPa, one fifth $\mathrm{O_2}$"),
    (8.8, r"Everest, 8.8 km:\\34 kPa, one fifth $\mathrm{O_2}$"),
]


@figure("f2-09-air-column", size=(w(0.75), 3.5),
        alt="A tall column beside a height scale in kilometres from 0 at the sea to 9 at the top. The column is"
            " packed with dots at the bottom and thins towards the top. Four heights are marked with the pressure and"
            " the share of oxygen: at the sea about 100 kilopascals, at 3 kilometres about 70, at 5.5 kilometres"
            " about 50, half the sea value, and at 8.8 kilometres, the summit of Everest, about 34, a third of the"
            " sea value. The share of oxygen is one fifth at every height.")
def air_column(c):
    c.arrow((0, 0), (0, 9.5 * KM), width=0.9)
    c.text((-0.04, 9.6 * KM), "km", pos="left")
    for km in (0, 3, 6, 9):
        c.tick((0, km * KM), (1, 0))
        c.text((-0.03, km * KM), str(km), pos="left")
    column(c, 0.3, 0, 0.85, 8.8 * KM, 130)
    for km, words in HEIGHTS:
        c.segment((1.15, km * KM), (1.4, km * KM), color="accent", width=0.9)
        lines(c, (1.46, km * KM), words, pos="right", align="left")
    c.text((1.35, -0.25), "same share of oxygen, fewer molecules in a breath", pos="below", color="mutedtext")
