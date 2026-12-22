"""C1, Chapter 4, fig:lab-plot. The simulated mass of one pile of potato slices as it dries. A made-up run."""

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

# One simulated pile from the table of 06-lab.md (Pile 3): fresh 27 g, dry 5.9 g. The data are made up for the lab.
DAYS = [0, 1, 2, 3]
MASS = [27.0, 11.0, 7.2, 6.0]
DRY = 5.9


@figure("c1-04-lab-plot", size=(3.9, 2.4), aspect="auto",
        alt="A graph of mass against time in days for one pile of potato slices. The mass starts near 27 grams, "
            "falls steeply over the first day, more slowly over the second, and flattens on the third at about 6 "
            "grams. A dashed line marks the flat dry mass. A bracket from the start down to the dashed line is marked "
            "water, about four fifths.")
def lab_plot(c):
    water_share = (MASS[0] - DRY) / MASS[0]
    assert MASS[0] == 27.0 and abs(DRY - 5.9) < 0.05 and abs(water_share - 0.8) < 0.03    # about four fifths is water
    ph.plot_frame(c, 0, 3.3, 0, 30, x="t", xunit="days", y="m", yunit="g",
                  xticks=[0, 1, 2, 3], yticks=[0, 10, 20, 30])
    c.segment((0, DRY), (3.3, DRY), color="muted", width=0.6, dash="dashed")
    c.label((3.25, DRY), r"\text{dry mass}", pos="above", color="muted")
    c.curve(list(zip(DAYS, MASS)), smooth=True)
    c.points(list(zip(DAYS, MASS)), color="accent", r=2.0)
    c.brace((0.5, MASS[0]), (0.5, DRY), r"\text{water, about } 4/5", color="accent")
