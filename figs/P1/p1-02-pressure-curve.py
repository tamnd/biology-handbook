"""P1, Chapter 2, fig:p1-02-pressure-curve (04-turgor-holds-the-leaf.md). The model of mod:p1-02-slack with chosen values: P_0 = Pi_0 = 0.6 MPa and w_0 = 0.10.
The turgor is P = P_0 (1 - w / w_0), and the osmotic pressure inside is Pi_0 / (1 - w)."""

import numpy as np

from _p1_02 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.9), 2.75
P0, W0 = 0.6, 0.10


@figure("p1-02-pressure-curve", size=(W, H), aspect="equal",
        alt="A graph. The horizontal axis is the share of the cell water that is lost, from 0 to 10 percent. The vertical axis is pressure from 0 to 0.8 megapascals. "
            "One line falls straight from 0.6 at no loss through 0.3 at 5 percent to 0 at 10 percent and is labelled turgor pressure. A second, dashed line rises "
            "slowly from 0.6 to 0.67 and is labelled osmotic pressure inside.")
def pressure_curve(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 10), (0, 0.8), box=(0.62, 0.62, W - 0.15, H - 0.30))
    f.axes("", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.2, 0.4, 0.6, 0.8], xticklabels=["0", "2", "4", "6", "8", "10"],
           yticklabels=["0", "0.2", "0.4", "0.6", "0.8"], grid=False)
    x = np.linspace(0, 10, 60)
    q = x / 100
    P, Pi = P0 * (1 - q / W0), P0 / (1 - q)
    assert abs(P[-1]) < 1e-9 and abs(Pi[-1] - 0.667) < 0.001
    c.path(np.array([f(a, b) for a, b in zip(x, P)]), color="series1", width=1.8)
    c.path(np.array([f(a, b) for a, b in zip(x, Pi)]), color="series2", width=1.8, dash="dashed")
    c.circle(f(5, 0.3), 0.035, fill="series1", color=None)
    m = f(5.3, 0.33)
    say(c, m[0], m[1], "turgor pressure", pos="right", color="series1")
    m = f(4.6, 0.715)
    say(c, m[0], m[1], "osmotic pressure inside", color="series2")
    say(c, (0.62 + W - 0.15) / 2, 0.16, r"water lost, in percent of a full cell")
    say(c, 0.72, H - 0.12, "pressure in MPa", pos="right")
