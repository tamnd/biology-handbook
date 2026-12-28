"""F2, Chapter 9, fig:opening-plate. The air as a column that thins with height, from the sea to the summit of
Everest, drawn against the mountain. The share of oxygen is one fifth at both heights; the pressure is a third at
the top."""

from _f2_09 import CODE, column, molecule, mountain, w
from _f2_kit import lines
from bhb.figlib import figure

HIGH = 2.8     # inches, from the sea to the summit


@figure("f2-09-opening-plate", size=(w(1), 3.5),
        alt="A tall column of air drawn against the side of a mountain, from the sea at the bottom to the summit of"
            " Everest at the top. At sea level the column is dense with dots, marked a pressure of about 100"
            " kilopascals. Near the summit, almost nine kilometres up, the dots are thin and far apart, marked a"
            " pressure of about 34 kilopascals, a third of the sea-level value. A small climber stands at the top. A"
            " key shows that the air is about one fifth oxygen at both heights, so the thin air at the top holds"
            " about a third as many oxygen molecules in each breath.")
def opening_plate(c):
    column(c, 0, 0, 0.85, HIGH, 130)
    x = 2.35
    c.segment((0.85, 0), (4.95, 0), color="water", width=1.4)
    mountain(c, x, 0, 2.6, HIGH)
    c.segment((0.85, HIGH), (x - 0.06, HIGH), color="accent", width=0.9, dash="dotted")
    # the climber on the summit, with a stick
    for p, q in (((-0.05, 0), (0, 0.13)), ((0.05, 0), (0, 0.13)), ((0, 0.13), (0, 0.26)), ((0, 0.23), (0.09, 0.17)),
                 ((0.09, 0.0), (0.09, 0.26))):
        c.segment((x + p[0], HIGH + p[1]), (x + q[0], HIGH + q[1]), color="accent", width=1.4)
    c.circle((x, HIGH + 0.31), 0.045, color=None, fill="accent")
    lines(c, (x + 0.35, HIGH - 0.08), r"the summit, 8.8 km:\\about 34 kPa", pos="right", align="left")
    lines(c, (3.75, 0.24), r"at the sea:\\about 100 kPa", pos="right", align="left")
    # the key
    molecule(c, (3.55, 1.72), 0.05, oxygen=True)
    lines(c, (3.65, 1.72), r"oxygen: one fifth\\at both heights", pos="right", align="left")
    molecule(c, (3.55, 1.25), 0.05)
    c.text((3.65, 1.25), "mostly nitrogen", pos="right")
