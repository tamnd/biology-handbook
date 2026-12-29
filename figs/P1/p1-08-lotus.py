"""P1, Chapter 8, fig:p1-08-lotus (section 6). A cut lotus flower and the oxygen that a flower uses (seymour1998)."""

from _p1_08 import lead, say, w
from _p1_08_lotus import cut_lotus
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.05


@figure("p1-08-lotus", size=(W, H), aspect="equal",
        alt="Left: a lotus flower cut in half. In the middle stands a cone with a flat top and small carpels in pits, thin stamens stand around it, and large pink petals "
            "close over them. The share of the oxygen that each part used is written beside it: receptacle 54 percent, petals 25, stamens 21. Right: a graph with air "
            "temperature from 10 to 40 degrees across and oxygen used by one flower in millilitres a minute from 0 to 3 upward. The line of the lotus falls from 2.8 at 10 "
            "degrees to 0.8 at 29 degrees and then stays level. A thin broken line, marked common plant parts, rises from left to right.")
def lotus(c):
    c.view(0, W, 0, H)
    x, y, s = 1.18, 0.86, 1.42
    cut_lotus(c, x, y, s)
    say(c, 0.02, H - 0.12, "petals 25 \\%", pos="right")
    lead(c, (0.52, H - 0.24), (0.66, 1.62))
    say(c, 2.42, H - 0.12, "stamens 21 \\%", pos="left")
    lead(c, (1.86, H - 0.24), (x + 0.46, y + 0.54))
    say(c, 0.02, 0.16, "receptacle 54 \\%", pos="right")
    lead(c, (0.70, 0.28), (x - 0.06, y + 0.16))
    fr = ph.Frame(c, (10, 40), (0, 3), box=(2.94, 0.48, W - 0.16, H - 0.50))
    fr.axes("", "", xticks=(10, 20, 30, 40), yticks=(0, 1, 2, 3), xticklabels=("10", "20", "30", "40"), yticklabels=("0", "1", "2", "3"), grid=False, over=(0.10, 0.08))
    c.path([fr(10, 2.806), fr(29.1, 0.8), fr(40, 0.8)], color="rna", width=2.0)
    c.path([fr(10, 0.18), fr(20, 0.32), fr(30, 0.52), fr(40, 0.70)], color="ink", width=1.0, dash="dashed")
    q = fr(20.5, 1.95)
    say(c, q[0] + 0.04, q[1], "lotus", pos="right", color="rna")
    q = fr(39.5, 0.18)
    say(c, q[0], q[1], "common plant parts", pos="left")
    say(c, 2.66, H - 0.12, "oxygen in mL a minute", pos="right")
    say(c, (2.94 + W - 0.16) / 2, 0.13, "air in °C")
