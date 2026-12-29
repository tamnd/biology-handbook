"""B1, Chapter 5, fig:b1-05-hydrogen-window (section 5). The free energy of the two partners against the pressure of hydrogen, for one mole of methane.

Two ethanol: 2 x 9.6 + 4 x 5.708 log10 p. One methane: -130.3 - 4 x 5.708 log10 p, in kJ, at 25 degrees and with all else at standard conditions."""

from _b1_05 import SHADE, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 3.3
L = 5.708


def ethanol(x):
    return 2 * 9.6 + 4 * L * x


def methane(x):
    return -130.3 - 4 * L * x


@figure("b1-05-hydrogen-window", size=(W, H), aspect="equal",
        alt="A graph with two straight lines. Horizontal axis: the pressure of hydrogen, from ten to the minus seven to one bar. Vertical axis: the free energy "
            "change for each mole of methane, from minus 150 to 50 kilojoules. The line of the ethanol eater rises to the right and crosses zero at about 0.14 bar. "
            "The line of the methane maker falls to the right and crosses zero at about two millionths of a bar. Between the two crossings lies a shaded window in "
            "which both lines are below zero.")
def window(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (-7, 0), (-150, 50), box=(0.52, 0.60, W - 0.24, H - 0.40))
    lo, hi = -130.3 / (4 * L), -2 * 9.6 / (4 * L)
    c.polygon(f.pts([lo, hi, hi, lo], [-150, -150, 0, 0]), fill=SHADE, color=None)
    f.axes("", "", xticks=range(-7, 1), xticklabels=[f"10^{{{k}}}" for k in range(-7, 0)] + ["1"], yticks=range(-150, 51, 50), over=(0.12, 0.12))
    c.path([f(-7, 0), f(0, 0)], color="ink", width=0.9)
    f.curve(ethanol, -7, 0, color="accent", width=1.8)
    f.curve(methane, -7, 0, color="ink", width=1.8)
    say(c, 0.10, H - 0.13, "free energy change (kJ)", pos="right")
    say(c, (f(-7, 0)[0] + f(0, 0)[0]) / 2, 0.16, "pressure of hydrogen (bar)")
    say(c, f(-5.6, 0)[0], f(0, -134)[1], "ethanol eater", pos="right", color="accent")
    say(c, f(-0.95, 0)[0], f(0, -134)[1], "methane maker", pos="left")
    say(c, f((lo + hi) / 2, 0)[0], f(0, -16)[1], "both gain")
