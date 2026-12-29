"""M1, Chapter 8, fig:m1-08-half-point (section 3). The curve of one pocket on an even axis and on an axis in tens."""

from _m1_08 import Plot, inch, one_pocket, say
from bhb.figlib import figure

W, H = 5.29, 2.55


@figure("m1-08-half-point", size=(W, H), panels=2, cols=2, share=False,
        alt="Two graphs of the share of full pockets, 0 to 1. Panel a: free ligand from 0 to 12 times the constant on an even axis, with dots at 0.5 and 0.91. "
            "Panel b: an axis in tens, from a hundredth to a thousand. Two curves of the same S shape, one shifted to the right. Dots mark 0.09, 0.5 and 0.91.")
def half_point(a, b):
    w, h = 2.54, 2.12
    for c in (a, b):
        inch(c, w, h)
    f = Plot(a, (0.38, 0.50, 2.34, 1.66), (0, 12), (0, 1))
    a.path([f(0, 1), f(12, 1)], color="light", width=0.8)
    f.axes([0, 1, 5, 10], [0, 0.5, 1], r"free ligand, in units of $K_\mathrm{d}$", "share of full pockets")
    f.guide((0, 0.5), (1, 0.5), (1, 0))
    f.guide((0, 10 / 11), (10, 10 / 11), (10, 0))
    f.curve(lambda x: one_pocket(x, 1), 0, 12)
    f.dot(1, 0.5, color="accent", r=2.8)
    f.dot(10, 10 / 11, color="accent", r=2.8)
    say(a, *f(1.5, 0.46), "0.5", pos="right", gap=0)
    say(a, *f(10, 0.76), "0.91", pos="left", gap=3)
    a.caption = "an even axis"
    g = Plot(b, (0.38, 0.50, 2.34, 1.66), (0.01, 1000), (0, 1), log=True)
    b.path([g(0.01, 1), g(1000, 1)], color="light", width=0.8)
    g.axes([0.01, 0.1, 1, 10, 100], [0, 0.5, 1], r"free ligand, in units of $K_\mathrm{d}$", "share of full pockets",
           xnames=["0.01", "0.1", "1", "10", "100"])
    g.curve(lambda x: one_pocket(x, 1), 0.01, 1000)
    g.curve(lambda x: one_pocket(x, 30), 0.01, 1000, dash="dashed", width=1.3)
    for x, y, words, pos in ((0.1, 1 / 11, "0.09", "above left"), (1, 0.5, "0.5", "left"), (10, 10 / 11, "0.91", "left")):
        g.dot(x, y, color="accent", r=2.8)
        say(b, *g(x, y), words, pos=pos, gap=4)
    b.caption = "an axis in tens"
