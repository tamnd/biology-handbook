"""P1, Chapter 13, fig:p1-13-dose (03-auxin-the-substance-that-moves.md). The oat test: bend against indole-3-acetic acid in the agar. The ten points are read off figure 19 of
Went and Thimann 1937, good to about half a degree."""

from _p1_13 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.92), 2.75
DOSE = (0.02, 0.04, 0.08, 0.12, 0.155, 0.195, 0.245, 0.31, 0.385, 0.48)
BEND = (1, 4, 8.3, 11.7, 16.5, 20.3, 20.3, 18.6, 22.3, 21)


@figure("p1-13-dose", size=(W, H), aspect="equal",
        alt="A plot with the amount of indole-3-acetic acid in the agar in milligrams for each litre from 0 to 0.5 on the horizontal axis, and the bend of the oat stump in "
            "degrees from 0 to 25 on the vertical axis. Ten points. They rise along a straight line from 1 degree at 0.02 to about 20 degrees at 0.2, and then stay between "
            "18 and 23 degrees up to 0.48.")
def dose(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 0.5), (0, 25), box=(0.55, 0.62, W - 0.15, H - 0.30))
    f.axes("", "", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 5, 10, 15, 20, 25], xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"],
           yticklabels=["0", "5", "10", "15", "20", "25"], grid=False)
    c.path([f(0, 0), f(0.2, 20.8)], color="muted", width=1.2)
    c.path([f(0.2, 20.8), f(0.5, 20.8)], color="muted", width=1.2, dash="dashed")
    for x, y in zip(DOSE, BEND, strict=True):
        c.circle(f(x, y), 0.045, fill="accent", color=None)
    m = f(0.14, 9.5)
    say(c, m[0], m[1], "more auxin, more bend", pos="right")
    m = f(0.36, 15.4)
    say(c, m[0], m[1], "no more bend")
    say(c, (0.55 + W - 0.15) / 2, 0.20, "auxin in the agar, in mg for each litre")
    say(c, 0.60, H - 0.12, "bend in degrees", pos="right")
