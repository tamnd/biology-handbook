"""C1, Chapter 2, fig:exr-two-jellies. An exercise: two straight lines of depth squared against time."""

from bhb.figlib import HALF, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY  # noqa: F401


@figure("c1-02-exr-two-jellies", size=(HALF, 2.6), aspect="auto",
        alt="A graph with time from 0 to 10 hours across and the square of the depth from 0 to 20 square "
            "millimetres up. Two straight lines start at zero. Line A passes through 16 at 8 hours. Line B "
            "passes through 4 at 8 hours.")
def exr_two_jellies(c):
    f = ph.Frame(c, (0, 10), (0, 20))
    f.axes(x=r"\mathrm{time}", y=r"\mathrm{depth}^2", xunit=r"\mathrm{h}", yunit=r"\mathrm{mm}^2",
           xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 4, 8, 12, 16, 20], grid=True, over=(0.4, 0.8))
    f.curve(lambda t: 16 / 8 * t, 0, 9.5, color=KEY, width=1.4, label=r"A", at=0.9, pos="above left")
    f.curve(lambda t: 4 / 8 * t, 0, 10, color="muted", width=1.4, label=r"B", at=0.9, pos="above left")
    f.point(8, 16, color=KEY, r=1.8)
    f.point(8, 4, color="muted", r=1.8)
