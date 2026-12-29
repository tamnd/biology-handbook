"""E4, Chapter 14, fig:e4-14-iridium (01-a-thin-clay-at-gubbio.md). Iridium against depth in Section 4 of the core of Hole 577B, 42 slices of
1 cm with one standard deviation, from data/E4/iridium-577b (Table 1 of Michel and co-workers, 1985)."""

from _e4_14 import NEW, OLD, box, say, slices, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.9), 3.5


@figure("e4-14-iridium", size=(W, H), aspect="equal",
        alt="Iridium in parts per billion, from 0 to 6, against depth from 35 to 112 centimetres, with the oldest mud at the bottom. The points stay near zero up to 74 centimetres, "
            "leap to about 5 at 73, reach 5.61 at 70 to 71, and fall slowly to near zero at 50. A dashed line at 72 is the boundary of the fossils.")
def iridium(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 6), (113, 34), box=(0.5, 0.52, W - 0.2, H - 0.36))
    x0, x1 = f(0, 0)[0], f(6, 0)[0]
    line72 = f(0, 72)[1]
    box(c, x0, f(0, 113)[1], x1, line72, OLD, color=None)
    box(c, x0, line72, x1, f(0, 34)[1], NEW, color=None)
    f.axes("", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(110, 100, 90, 80, 70, 60, 50, 40), grid=False, over=(0.1, 0.08))
    c.segment((x0, line72), (x1, line72), color="ink", width=1.1, dash="dashed")
    for d, v, e in slices():
        c.segment(f(v - e, d), f(v + e, d), color="accent", width=1.1)
        c.point(f(v, d), r=2.0, color="accent")
    say(c, x1 - 0.08, f(0, 39)[1], "Paleogene", pos="left")
    say(c, x1 - 0.08, f(0, 107)[1], "Cretaceous", pos="left")
    say(c, x1 - 0.08, f(0, 77.5)[1], "boundary of the fossils", pos="left")
    say(c, (x0 + x1) / 2, 0.17, "iridium, parts per billion")
    say(c, 0.02, H - 0.1, "depth in the section, cm", pos="right")
