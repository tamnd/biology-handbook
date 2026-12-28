"""C1, Chapter 4, fig:lab-plot. The simulated mass of one pile of potato slices as it dries. A made-up run."""

from _c1_kit import inches
from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

# One simulated pile from the table of 06-lab.md (Pile 3): fresh 27 g, dry 5.9 g. The data are made up for the lab.
DAYS = [0, 1, 2, 3]
MASS = [27.0, 11.0, 7.2, 6.0]
DRY = 5.9


@figure("c1-04-lab-plot", size=(3.95, 2.5), alt="A graph of mass against time in days for one pile of potato slices. The mass starts near 27 grams, "
            "falls steeply over the first day, more slowly over the second, and flattens on the third at about 6 "
            "grams. A dashed line marks the flat dry mass. A bracket from the start down to the dashed line is marked "
            "water, about four fifths.")
def lab_plot(c):
    water_share = (MASS[0] - DRY) / MASS[0]
    assert MASS[0] == 27.0 and abs(DRY - 5.9) < 0.05 and abs(water_share - 0.8) < 0.03    # about four fifths is water
    inches(c, 3.95, 2.5)
    f = ph.Frame(c, (0, 3.3), (0, 30), box=(0.3, 0.42, 3.55, 2.15))
    f.axes(x="", y="m", yunit="g", xticks=[0, 1, 2, 3], yticks=[0, 10, 20, 30], over=0.15)
    c.label((3.8, 0.0), r"t\ (\text{days})", pos="above left", gap=0)
    c.path([f(0, DRY), f(3.3, DRY)], color="mutedtext", width=0.8, dash="dashed")
    c.text(f(3.25, DRY), r"\text{dry mass}", pos="below left", color="mutedtext", gap=3)
    c.path([f(0, MASS[0]), f(1.75, MASS[0])], color="accent", width=0.6, dash="dashed")
    c.spline([f(*p) for p in zip(DAYS, MASS)], color="accent", width=1.3)
    for p in zip(DAYS, MASS):
        c.point(f(*p), color="accent", r=2.0)
    c.brace(f(1.8, MASS[0]), f(1.8, DRY), r"\text{water, about } 4/5", color="accent")
