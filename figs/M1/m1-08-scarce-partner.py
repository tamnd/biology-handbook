"""M1, Chapter 8, fig:m1-08-scarce-partner (section 6). One dissociation constant and three amounts of ligand."""

from _m1_08 import Plot, inch, pair, say
from bhb.figlib import figure

W, H = 5.29, 2.75
K = 1.0


@figure("m1-08-scarce-partner", size=(W, H),
        alt="Share of the ligand that is bound, 0 to 1, against the total protein, 0 to 40 micromoles in a litre. Three curves. With 0.1 of ligand the curve rises "
            "steeply, with its half point at 1.05. With 5 of ligand the half point is at 3.5. With 20 the curve is nearly a straight line up to 20 and then "
            "bends to the flat, with the half point at 11.")
def scarce_partner(c):
    inch(c, W, H)
    f = Plot(c, (0.42, 0.56, 4.96, 2.26), (0, 40), (0, 1))
    c.path([f(0, 1), f(40, 1)], color="light", width=0.8)
    f.axes([0, 10, 20, 30, 40], [0, 0.5, 1], r"total protein (µmol/L)", "share of the ligand that is bound")
    f.guide((0, 0.5), (11, 0.5))
    for lig, dash, width in ((0.1, "solid", 1.9), (5.0, "dashed", 1.7), (20.0, "dash dot", 1.7)):
        f.curve(lambda p, q=lig: pair(p, q, K) / q if p else 0.0, 0, 40, dash=dash, width=width)
        half = K + lig / 2
        assert abs(pair(half, lig, K) / lig - 0.5) < 1e-9
        f.guide((half, 0.5), (half, 0))
        f.dot(half, 0.5, color="accent", r=2.8)
    for lig, y, dash in ((0.1, 0.46, "solid"), (5.0, 0.32, "dashed"), (20.0, 0.18, "dash dot")):
        q = f(17.5, y)
        c.path([q, (q[0] + 0.42, q[1])], color="protein", width=1.7, dash=dash)
        say(c, q[0] + 0.50, q[1], f"ligand {lig:g}, half point {K + lig / 2:g}", pos="right", gap=0)
