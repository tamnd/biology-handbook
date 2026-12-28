"""E1, Chapter 1, fig:e1-01-paper-moths. A simulated result of lab:e1-01-paper-moths: light moths in each 100 at the
start and after each of five rounds, for moths searched for on dark bark and for moths drawn from a bag without looking.
The numbers are made up by a small computer model in which a light moth on dark bark is found 1.8 times as easily."""

from _e1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

BARK = [50, 42, 28, 22, 16, 12]
BAG = [50, 40, 42, 46, 46, 52]


@figure("e1-01-paper-moths", size=(w(0.85), 2.8), aspect="auto",
        alt="A graph of the number of light moths in each 100, from 0 to 60, against the round, from 0 to 5. Both lines"
            " start at 50. The line for the search on dark bark falls to 42, 28, 22, 16 and 12. The line for the draw"
            " from a bag goes to 40, 42, 46, 46 and 52.")
def paper_moths(c):
    c.axes(0, 5.4, 0, 60, xlabel="", ylabel="", xticks=[0, 1, 2, 3, 4, 5], yticks=[20, 40, 60],
           origin=(0, 0), zero="", over=0.01)
    for rows, colour, dash, hollow in ((BARK, "series1", "solid", False), (BAG, "series2", "dashed", True)):
        c.polyline(list(enumerate(rows)), color=colour, width=1.2, dash=dash)
        for x, v in enumerate(rows):
            c.point((x, v), color=colour, hollow=hollow, r=2.2)
    c.text((3.3, 54), "drawn from a bag", pos="center", color="series2")
    c.text((1.5, 12), "searched for on bark", pos="center", color="series1")
    c.text((0, 66), "light moths in each 100", pos="right")
    c.text((2.6, -11), "round", pos="center")
