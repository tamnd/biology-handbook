"""P1, Chapter 8, fig:p1-08-light-curve (section 4). Net gain of an ivy leaf in weak light (gubb2018)."""

from _p1_08 import say, w
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(0.95), 3.00
R, L = 1.2, 30.9                             # the loss in the dark and the light compensation point


@figure("p1-08-light-curve", size=(W, H), aspect="equal",
        alt="A graph with light from 0 to 100 micromoles across and net gain of carbon dioxide from minus 2 to 3 upward. A straight line starts at minus 1.2 in the dark, "
            "crosses zero at 30.9, and reaches 2.7 at 100. The area below zero is shaded and marked loss, and the area above zero is marked gain. Two points mark the "
            "measured values at 0 and at 30.9.")
def curve(c):
    c.view(0, W, 0, H)
    fr = ph.Frame(c, (0, 100), (-2, 3), box=(0.46, 0.48, W - 0.24, H - 0.34))
    c.polygon([fr(0, 0), fr(0, -R), fr(L, 0)], fill=tint("rna", 0.62), color=None)
    c.polygon([fr(L, 0), fr(100, 0), fr(100, R * 100 / L - R)], fill=tint("plastid", 0.72), color=None)
    fr.axes("", "", xticks=(0, 20, 40, 60, 80, 100), yticks=(-2, -1, 0, 1, 2, 3), xticklabels=("0", "20", "40", "60", "80", "100"), yticklabels=("$-2$", "$-1$", "0", "1", "2", "3"), grid=False,
            over=(0.10, 0.06))
    c.segment(fr(0, 0), fr(100, 0), color="ink", width=0.8)
    c.segment(fr(0, -R), fr(100, R * 100 / L - R), color="ink", width=1.8)
    for q in (fr(0, -R), fr(L, 0)):
        c.point(q, r=2.6, color="ink")
    x, y = fr(20, -1.2)
    say(c, x, y, "loss")
    x, y = fr(80, 0.75)
    say(c, x, y, "gain")
    x, y = fr(L, 0)
    c.arrow((x - 0.10, y + 0.62), (x - 0.02, y + 0.09), color="ink", width=1.0)
    say(c, x - 0.12, y + 0.74, "30.9: gain equals loss")
    say(c, 0.02, H - 0.10, "net gain in micromoles", pos="right")
    say(c, (0.46 + W - 0.24) / 2, 0.13, "light in micromoles")
