"""M1, Chapter 11, fig:m1-11-same-half-point (section 4). Three experiments of 1913 with two amounts of enzyme, and the direct fits."""

from _m1_11 import Plot, dot, law, rates, say, square, triangle, w
from bhb.figlib import figure

W, H = w(1), 3.1
# the direct fits, without the flasks at 770 mmol/L: maximum rate in degrees per minute, Michaelis constant in mmol/L
FITS = {1: (0.0391, 17.9, "series2", square), 2: (0.0801, 17.8, "series1", dot), 4: (0.0403, 20.6, "series3", triangle)}


@figure("m1-11-same-half-point", size=(W, H), aspect="equal",
        alt="A plot of the first rate in degrees per minute, from 0 to 0.08, against sucrose from 0 to 400 millimoles per litre. Seven filled circles for the "
            "full amount of enzyme follow a curve that levels off near 0.08. Seven open squares and five open triangles for half the amount follow two curves near "
            "0.04. A dotted vertical line at 18 millimoles per litre meets the curves at about half of their heights.")
def same(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.62, 0.52, 4.20, 2.62), (0, 410), (0, 0.088))
    f.frame([(k, str(k)) for k in (0, 100, 200, 300, 400)], [(0, "0"), (0.02, "0.02"), (0.04, "0.04"), (0.06, "0.06"), (0.08, "0.08")])
    c.path([f(18, 0), f(18, 0.0801 / 2)], color="ink", width=1.0, dash="dotted")
    for (n, (v, k, color, mark)) in FITS.items():
        f.curve(lambda s, v=v, k=k: law(s, v, k), 0, 400, color=color, width=1.4)
        for s, r in rates(n):
            if s < 700:
                mark(c, f(s, r))
    say(c, 0.10, 2.96, "first rate in degrees per minute", pos="right", gap=0)
    say(c, 2.42, 0.13, "sucrose in mmol/L")
    say(c, f(18, 0)[0] + 0.08, 0.70, "18", pos="right", gap=0)
    x = 4.30
    say(c, x, f(0, 0.0765)[1], "full amount", pos="right", color="series1", gap=0)
    say(c, x, f(0, 0.0415)[1], "half amount", pos="right", gap=0)
