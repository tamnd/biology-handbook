"""F5, Chapter 10, fig:f5-10-final-size (04-the-final-size-of-an-outbreak.md). The final size as the crossing of a line and a
curve, and as a function of the basic reproduction number."""

import numpy as np

from _f5_10 import CODE, Plot, final, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.65


@figure("f5-10-final-size", size=(W, H), aspect="equal",
        alt="Panel a: the straight line z and two curves 1 minus e to the minus R nought z, from z 0 to 1. The curve for R"
            " nought 2 starts steeper than the line, bends and crosses it at a filled dot at z 0.80. The curve for R"
            " nought 0.8 lies below the line from the start and meets it at 0 only. Panel b: final share infected z"
            " against R nought from 0 to 5. It is 0 up to 1, then rises steeply: 0.58 at 1.5, 0.80 at 2, 0.94 at 3, 0.99"
            " at 5.")
def final_size(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.54), "\\strut (a)~both sides of the equation", pos="right")
    f = Plot(c, (0, 1), (0, 1), (0.4, 0.5, 2.2, 2.15))
    f.axes((0, 0.5, 1), (0, 0.5, 1), "share of people infected, $z$")
    x = np.linspace(0, 1, 60)
    f.line((0, 1), (0, 1), color="ink", width=1.2)
    f.line(x, 1 - np.exp(-2 * x), color="accent", width=1.7)
    f.line(x, 1 - np.exp(-0.8 * x), color="accent", width=1.7, dash="dashed")
    z = final(2)
    f.dot(z, z, "accent", r=0.045)
    f.say(0.33, 0.70, "$R_0 = 2$", pos="center")
    f.say(0.80, 0.32, "$R_0 = 0.8$", pos="center")
    f.say(1.0, 1.02, "$z$")
    c.text((2.72, 2.54), "\\strut (b)~final size, $z$", pos="right")
    g = Plot(c, (0, 5), (0, 1), (3.05, 0.5, 5.05, 2.15))
    g.axes(range(6), (0, 0.5, 1), "$R_0$")
    r = np.concatenate([[0, 1], 1 + np.linspace(0.02, 1, 30) ** 1.6 * 4])
    g.line(r, [final(q) for q in r], color="accent", width=1.7)
    c.path([g(2, 0), g(2, z), g(0, z)], color="mutedtext", width=0.8, dash="dashed")
    g.dot(2, z, "accent", r=0.045)
    g.say(2.15, z - 0.06, "0.80")
