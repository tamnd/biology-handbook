"""F2, Chapter 9, fig:air-column. The air as a column that thins with height, beside a scale in kilometres. The
pressure falls fast low down and slower high up; the share of oxygen stays one fifth all the way."""

import math

from _f2_09 import CODE, pressure, w  # noqa: F401
from bhb.figlib import figure, tint

HEIGHTS = [
    (0.0, "about 100 kPa", "one fifth O2"),
    (3.0, "about 70 kPa", "one fifth O2"),
    (5.5, "about 50 kPa", "one fifth O2"),
    (8.8, "about 34 kPa", "one fifth O2"),
]
TOP = 9.0
CX0, CX1 = 1.8, 3.0


@figure("f2-09-air-column", size=(w(0.75), 3.5), aspect="auto",
        alt="A tall column beside a height scale in kilometres from 0 at the sea to 9 at the top. The column is"
            " packed with dots at the bottom and thins towards the top. Four heights are marked with the pressure and"
            " the share of oxygen: at the sea about 100 kilopascals, at 3 kilometres about 70, at 5.5 kilometres"
            " about 50, half the sea value, and at 8.8 kilometres, the summit of Everest, about 34, a third of the"
            " sea value. The share of oxygen is one fifth at every height.")
def air_column(c):
    # height scale
    c.segment((1.2, 0), (1.2, TOP + 0.3), color="ink", width=0.9, arrow="->")
    c.text((1.2, TOP + 0.3), r"\mathrm{km}", pos="left", size="footnotesize")
    for km in (0, 3, 6, 9):
        c.tick((1.2, km), (1, 0))
        c.text((1.2, km), str(km), pos="left", size="footnotesize")
    # the column
    c.rounded_rect(CX0, 0, CX1, 8.8, 0.06, color="ink", width=1.0, fill=tint("water", 0.9))
    for i in range(260):
        s = (i * 2654435761) % 2147483647
        y = (s % 10000) / 10000 * 8.8
        t = ((s // 10000) % 10000) / 10000
        xr = ((s // 100000000) % 10000) / 10000
        if t < pressure(y) / 100.0:
            c.point((CX0 + 0.12 + xr * (CX1 - CX0 - 0.24), y), color="muted", r=1.3)
    # the marked heights
    for km, plab, olab in HEIGHTS:
        summit = km > 8.0
        c.segment((CX1, km), (CX1 + 0.2, km), color="accent", width=0.7)
        c.text((CX1 + 0.3, km), f"{plab}, {olab}", pos="right", size="footnotesize",
               color="accent" if summit else "ink")
    c.text((2.4, -0.7), "Everest at the top", pos="below", size="footnotesize", color="mutedtext")
