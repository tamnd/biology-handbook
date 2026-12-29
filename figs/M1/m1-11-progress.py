"""M1, Chapter 11, fig:m1-11-progress (section 1). Two time courses of 1913 with the first rates that the paper prints."""

from _m1_11 import Plot, dot, run, say, w
from bhb.figlib import figure

W, H = w(1), 2.85


@figure("m1-11-progress", size=(W, H), aspect="equal",
        alt="Two plots of the fall of the reading in degrees against the time in minutes, from 0 to 120. Left, 333 millimoles of sucrose per litre: points at 1, 7, "
            "14, 26, 49, 75 and 117 minutes rise to 3.97 degrees and stay close to a straight line of 0.0364 degrees in a minute. Right, 20.8 millimoles per litre: "
            "points at 1, 6, 17, 27, 38, 62 and 95 minutes rise to 0.73 degrees at 38 minutes and 1.02 at 95, and bend over below a dashed line at 1.19 degrees, "
            "where all the sugar would be cut. The straight line of 0.0211 degrees in a minute leaves the points after about 40 minutes.")
def progress(c):
    c.view(0, W, 0, H)
    for x0, number, words, top, ticks, slope, end in ((0.44, "1", "333 mmol/L", 5.0, (0, 1, 2, 3, 4, 5), 0.0364, 126), (3.10, "5", "20.8 mmol/L", 1.5, (0, 0.5, 1, 1.5), 0.0211, 66)):
        f = Plot(c, (x0, 0.52, x0 + 2.02, 2.30), (0, 126), (0, top))
        f.frame([(k, str(k)) for k in (0, 30, 60, 90, 120)], [(k, f"{k:g}") for k in ticks])
        c.path([f(0, 0), f(end, slope * end)], color="ink", width=1.1)
        for t, r in run(number):
            if t <= 120:
                dot(c, f(t, r))
        say(c, x0 + 1.03, 0.13, "time in minutes")
        say(c, x0 - 0.38, 2.70, "fall in degrees", pos="right", gap=0)
        say(c, x0 + 2.10, 0.70, words, pos="left", gap=0)
        if number == "5":
            c.path([f(0, 1.19), f(126, 1.19)], color="muted", width=1.0, dash="dashed")
            say(c, f(126, 0)[0] + 0.04, f(0, 1.19)[1] + 0.13, "all cut", pos="left", gap=0)
