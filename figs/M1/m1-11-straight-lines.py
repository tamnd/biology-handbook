"""M1, Chapter 11, fig:m1-11-straight-lines (section 6). Seven flasks of experiment 2 as rates and as reciprocals, with one error of 0.002."""

from _m1_11 import Plot, bar, dot, law, rates, say, w
from bhb.figlib import figure

W, H = w(1), 3.05
ERR = 0.002
FIT = (0.0801, 17.8)              # the direct fit
LINE = (0.0762, 15.0)             # the straight line through the reciprocals


@figure("m1-11-straight-lines", size=(W, H), aspect="equal",
        alt="Two plots of the same seven flasks. Left, the rate in degrees per minute against sucrose from 0 to 400 millimoles per litre: seven points with equal "
            "short error bars along a curve that levels off. Right, one divided by the rate, from 0 to 40, against one divided by the sucrose, from 0 to 0.13: the same points "
            "along a straight line. Four of them crowd at the left with error bars smaller than the dots, and the last at the far right has the longest bar.")
def lines(c):
    c.view(0, W, 0, H)
    rows = [(s, v) for s, v in rates(2) if s < 700]
    assert len(rows) == 7
    f = Plot(c, (0.56, 0.52, 2.42, 2.42), (0, 410), (0, 0.09))
    f.frame([(k, str(k)) for k in (0, 200, 400)], [(0, "0"), (0.04, "0.04"), (0.08, "0.08")])
    f.curve(lambda s: law(s, *FIT), 0, 400, color="protein", width=1.4)
    for s, v in rows:
        p = f(s, v)
        bar(c, p[0], f(s, v - ERR)[1], f(s, v + ERR)[1])
        dot(c, p, 0.036)
    g = Plot(c, (3.14, 0.52, 4.98, 2.42), (0, 0.138), (0, 44))
    g.frame([(0, "0"), (0.05, "0.05"), (0.1, "0.1")], [(0, "0"), (20, "20"), (40, "40")])
    c.path([g(q, 1 / LINE[0] + LINE[1] / LINE[0] * q) for q in (0, 0.136)], color="protein", width=1.4)
    for s, v in rows:
        p = g(1 / s, 1 / v)
        bar(c, p[0], g(0, 1 / (v + ERR))[1], g(0, 1 / (v - ERR))[1])
        dot(c, p, 0.036)
    say(c, 0.10, 2.80, "rate", pos="right", gap=0)
    say(c, 2.82, 2.80, "1 / rate", pos="right", gap=0)
    say(c, 1.49, 0.13, "sucrose in mmol/L")
    say(c, 4.06, 0.13, "1 / sucrose")
