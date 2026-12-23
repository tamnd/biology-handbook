"""F2, Chapter 9, fig:opening-plate. The air as a column that thins with height, from the sea to the summit of
Everest, drawn against the mountain. The share of oxygen is one fifth at both heights; the pressure is a third at
the top."""

from _f2_09 import CODE, pressure, w  # noqa: F401
from bhb.figlib import figure, tint

TOP = 8.8


@figure("f2-09-opening-plate", size=(w(1), 3.5), aspect="auto",
        alt="A tall column of air against the side of a mountain, from the sea at the bottom to the summit of Everest"
            " at the top. At sea level the column is dense with dots, marked a pressure of about 100 kilopascals."
            " Near the summit, almost nine kilometres up, the dots are thin and far apart, marked about 34"
            " kilopascals, a third of the sea value. A small climber stands at the top. A key notes that the air is"
            " about one fifth oxygen at both heights, so the thin air holds about a third as many oxygen molecules in"
            " each breath.")
def opening_plate(c):
    # the air column
    c.rounded_rect(0.8, 0, 2.4, TOP, 0.06, color="ink", width=1.0, fill=tint("water", 0.9))
    for i in range(320):
        s = (i * 2654435761) % 2147483647
        y = (s % 10000) / 10000 * TOP
        t = ((s // 10000) % 10000) / 10000
        xr = ((s // 100000000) % 10000) / 10000
        if t < pressure(y) / 100.0:
            c.point((0.95 + xr * 1.3, y), color="muted", r=1.3)
    # the mountain
    c.polygon([(3.2, 0), (6.4, TOP), (9.0, 0)], fill=tint("ink", 0.85), color="ink", width=0.9)
    c.point((6.4, TOP), color="accent", r=2.4)
    c.text((6.4, TOP + 0.2), "a climber on the summit", pos="above", size="footnotesize", color="accent")
    # labels at the two heights
    c.segment((2.4, 0.2), (3.0, 0.2), color="ink", width=0.6)
    c.text((3.1, 0.4), "sea level, about 100 kPa", pos="right", size="footnotesize", color="ink")
    c.segment((2.4, TOP), (5.4, TOP), color="accent", width=0.6, dash="dotted")
    c.text((2.6, TOP + 0.5), "Everest, 8.8 km, about 34 kPa", pos="right", size="footnotesize", color="accent")
    c.text((4.6, -0.7), "air is one fifth oxygen at both heights", pos="below", size="footnotesize",
           color="mutedtext")
