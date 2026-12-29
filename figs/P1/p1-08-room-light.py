"""P1, Chapter 8, fig:p1-08-room-light (section 4). Light compensation points of six houseplants, mean and standard error (gubb2018)."""

from _p1_08 import LEAF, box, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
PLANTS = (("peace lily ‘Verdi’", 20.1, 9.8), ("ivy", 30.9, 3.9), ("peace lily ‘Bellini’", 31.9, 11.7), ("ZZ plant", 64.7, 15.7), ("dracaena ‘Lemon Lime’", 92.9, 7.1),
          ("dracaena ‘Golden Coast’", 95.6, 13.2))
X0, X1 = 1.92, W - 0.14
Y0, STEP = 0.52, 0.31


@figure("p1-08-room-light", size=(W, H), aspect="equal",
        alt="Six horizontal bars on a scale of light from 0 to 110 micromoles, each with a thin line for the standard error. Peace lily 'Verdi' 20.1, ivy 30.9, peace lily "
            "'Bellini' 31.9, ZZ plant 64.7, dracaena 'Lemon Lime' 92.9, dracaena 'Golden Coast' 95.6. A pale band from 1 to 50 is marked: light in a room. The first "
            "three bars end inside the band and the last three outside it.")
def points(c):
    c.view(0, W, 0, H)
    at = lambda v: X0 + v / 110 * (X1 - X0)
    top = Y0 + STEP * len(PLANTS)
    box(c, at(1), Y0, at(50), top, fill=tint("wall", 0.80), color=None)
    say(c, at(25.5), top + 0.14, "light in a room")
    for k, (name, mean, err) in enumerate(PLANTS):
        y = top - STEP * (k + 0.5)
        box(c, X0, y - 0.085, at(mean), y + 0.085, fill=LEAF)
        c.segment((at(mean - err), y), (at(mean + err), y), color="ink", width=1.0)
        for v in (mean - err, mean + err):
            c.segment((at(v), y - 0.045), (at(v), y + 0.045), color="ink", width=1.0)
        say(c, X0 - 0.08, y, name, pos="left")
    c.segment((X0, Y0), (X0, top), color="ink", width=1.0)
    c.segment((X0, Y0), (X1 + 0.08, Y0), color="ink", width=1.0)
    for v in (0, 20, 40, 60, 80, 100):
        c.segment((at(v), Y0), (at(v), Y0 - 0.05), color="ink", width=0.8)
        say(c, at(v), Y0 - 0.17, str(v))
    say(c, (X0 + X1) / 2, 0.12, "light in micromoles")
