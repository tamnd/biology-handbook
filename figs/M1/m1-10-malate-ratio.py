"""M1, Chapter 10, fig:m1-10-malate-ratio (section 3). The ratio of malate to fumarate against the time, from the table of Krebs 1953."""

from _m1_10 import Plot, say, w
from bhb.figlib import figure

W, H = w(0.9), 3.0
FRESH = [(2, 4.34), (4, 4.41), (5, 4.37), (7, 4.52), (2.5, 4.42), (5, 4.43), (24, 4.52)]
STORED = [(2, 2.55), (4, 3.37), (6, 4.29)]
MEAN = 4.42


@figure("m1-10-malate-ratio", size=(W, H), aspect="equal",
        alt="A plot of the ratio of malate to fumarate, from 0 to 5, against the time in hours, from 0 to 8, with a gap and then 24 hours. A dashed level line "
            "stands at 4.42. Filled circles for the fresh enzyme lie close to the line at 2, 2.5, 4, 5, 5, 7 and 24 hours. Open squares for the stored enzyme "
            "lie at 2.55 after two hours, 3.37 after four hours and 4.29 after six hours, and rise towards the same line.")
def ratio(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.46, 0.50, 4.40, 2.58), (0, 9.6), (0, 5))
    f.frame([(k, str(k)) for k in (0, 2, 4, 6, 8)] + [(9.2, "24")], [(k, str(k)) for k in range(6)], over=0.20)
    at = lambda t: 9.2 if t == 24 else t
    x = f(8.6, 0)[0]
    c.polygon([(x - 0.05, 0.44), (x + 0.03, 0.44), (x + 0.05, 0.56), (x - 0.03, 0.56)], fill="white", color=None)
    for u in (-0.04, 0.04):
        c.path([(x + u - 0.02, 0.43), (x + u + 0.02, 0.57)], width=0.8)
    c.path([f(0, MEAN), f(9.6, MEAN)], color="muted", width=0.9, dash="dashed")
    c.path([f(t, r) for t, r in STORED], color="series2", width=0.8)
    for t, r in STORED:
        p = f(t, r)
        c.polygon([(p[0] - 0.055, p[1] - 0.055), (p[0] + 0.055, p[1] - 0.055), (p[0] + 0.055, p[1] + 0.055), (p[0] - 0.055, p[1] + 0.055)], fill="white", color="series2", width=1.4)
    for t, r in FRESH:
        c.circle(f(at(t), r), 0.05, fill="series1", color="white", width=0.5)
    say(c, 0.10, H - 0.10, "malate to fumarate", pos="right", gap=0)
    say(c, f(4.8, 0)[0], 0.12, "time in hours")
    say(c, f(3.2, 4.90)[0], f(0, 4.92)[1], "fresh enzyme", color="series1")
    say(c, f(4.25, 3.25)[0], f(0, 3.22)[1], "stored enzyme", pos="right", color="series2")
