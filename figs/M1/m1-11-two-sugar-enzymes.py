"""M1, Chapter 11, fig:m1-11-two-sugar-enzymes (section 4). Hexokinase and glucokinase against glucose, with the simple law."""

from _m1_11 import Plot, law, say, w
from bhb.figlib import figure

W, H = w(0.95), 2.9


@figure("m1-11-two-sugar-enzymes", size=(W, H), aspect="equal",
        alt="A plot of the share of the top speed, from 0 to 1, against glucose from 0 to 20 millimoles per litre. The curve of hexokinase rises almost straight up "
            "and stays near 1. The curve of glucokinase rises slowly and reaches 0.71 at 20. Dotted lines at 5 and 10 millimoles per litre meet it at 0.38 and 0.56.")
def two(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.50, 0.52, 4.60, 2.42), (0, 20.4), (0, 1.0))
    f.frame([(k, str(k)) for k in (0, 5, 10, 15, 20)], [(0, "0"), (0.5, "0.5"), (1, "1")])
    f.curve(lambda s: law(s, 1, 0.1), 0, 20, color="series2", width=1.8, power=3)
    f.curve(lambda s: law(s, 1, 8), 0, 20, color="protein", width=2.0)
    for s in (5, 10):
        y = law(s, 1, 8)
        c.path([f(s, 0), f(s, 1 / 1.02)], color="ink", width=0.8, dash="dotted")
        c.circle(f(s, y), 0.05, fill="protein", color="protein")
        p = f(s, y)
        say(c, p[0] + 0.07, p[1] - 0.12, f"{y:.2f}", pos="right", gap=0)
    say(c, 0.10, 2.74, "share of the top speed", pos="right", gap=0)
    say(c, 2.55, 0.13, "glucose in mmol/L")
    say(c, f(13, 0)[0], f(0, 0.90)[1], "hexokinase", pos="right", color="series2", gap=0)
    say(c, f(13, 0)[0], f(0, 0.50)[1], "glucokinase", pos="right", color="protein", gap=0)
