"""A2, Chapter 5, fig:a2-05-bands-1954 (section 4). What two ideas predict for the width of the bands, with three sarcomeres at the scale of the axis."""

from _a2_05 import THICK, lead, sarcomere, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.55
BOX = (0.55, 0.52, 4.05, 2.42)
REST = 2.3             # micrometres, the length at rest
ALT = ("A graph with the length of a sarcomere on the horizontal axis, from 1.5 to 3.2 micrometres, and the width of a band on the vertical axis, from 0 to 2 "
       "micrometres. A level line at 1.5 is the dark band. A line that rises from 0 at the left to 1.7 at the right is the pale band. A dashed line that rises "
       "from about 1.0 to about 2.1 is what the idea of folding predicts for the dark band. It crosses the level line at 2.3, the length at rest. Three small "
       "drawings above the graph show the sarcomere at 1.7, 2.3 and 2.9 micrometres with a dark band of the same width in all three.")


@figure("a2-05-bands-1954", size=(W, H), aspect="equal", alt=ALT)
def bands(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1.5, 3.2), (0, 2.2), box=BOX)
    xs, ys = (1.5, 1.7, 2.0, 2.3, 2.6, 2.9, 3.2), (0, 0.5, 1.0, 1.5, 2.0)
    for v in xs:
        c.path([f(v, 0), f(v, 2.2)], color="light", width=0.5)
        c.segment(f(v, 0), f(v, -0.04), color="ink", width=0.8)
        say(c, f(v, 0)[0], BOX[1] - 0.14, f"${v:.1f}$")
    for v in ys:
        c.path([f(1.5, v), f(3.2, v)], color="light", width=0.5)
        say(c, BOX[0] - 0.05, f(1.5, v)[1], f"${v:.1f}$", pos="left")
    c.path([f(1.5, 2.2), f(1.5, 0), f(3.2, 0)], color="ink", width=1.0)
    say(c, (BOX[0] + BOX[2]) / 2, 0.14, "length of a sarcomere (micrometres)")
    say(c, 0.02, BOX[3] + 0.13, "width of a band (micrometres)", pos="right")
    c.path([f(1.5, THICK), f(3.2, THICK)], color="accent", width=2.4)
    c.path([f(1.5, 0), f(3.2, 3.2 - THICK)], color="ink", width=2.0)
    c.path([f(1.5, THICK * 1.5 / REST), f(3.2, THICK * 3.2 / REST)], color="accent", width=1.4, dash="dashed")
    say(c, BOX[2] + 0.08, f(0, THICK)[1] - 0.08, "dark band", pos="right", color="accent")
    say(c, BOX[2] + 0.08, f(0, 1.76)[1] + 0.01, "pale band", pos="right")
    say(c, BOX[2] + 0.08, f(0, 2.09)[1] + 0.03, "dark, if it folds", pos="right", color="accent")
    k = 0.40
    for v in (1.7, 2.3, 2.9):
        x = f(v, 0)[0]
        sarcomere(c, x, 3.08, k, v, 0.42, rows=3)
        say(c, x, 3.42, f"${v:.1f}$")
