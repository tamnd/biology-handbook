"""F5, Chapter 10, fig:f5-10-summary (summary.md). The boxes, the outbreak with its threshold and its remainder, and the three
statements of the chapter."""

from _f5_10 import CODE, ILL, OVER, SUS, Plot, box, flow, school, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1


@figure("f5-10-summary", size=(W, H), aspect="equal",
        alt="Left: boxes S, I and R in a row with two arrows. Right: the outbreak curve, with the threshold at its peak and a"
            " remainder of susceptible people at its end. Three lines below: grows above N over R nought; peak at N over R"
            " nought; ends with 1 minus z left.")
def summary(c):
    c.view(0, W, 0, H)
    y, xs = 2.0, (0.32, 1.2, 2.08)
    for x, name, colour in zip(xs, ("$S$", "$I$", "$R$"), (SUS, ILL, OVER), strict=True):
        box(c, x, y, name, colour)
    flow(c, (0.58, y), (0.94, y), width=1.4)
    flow(c, (1.46, y), (1.82, y), width=1.4)
    c.text((0.76, y - 0.28), "$\\beta S I/N$")
    c.text((1.64, y - 0.28), "$\\gamma I$")
    c.text((xs[1], y + 0.55), "$R_0 = \\beta/\\gamma$")
    f = Plot(c, (0, 50), (0, 1000), (2.95, 1.3, 4.6, 2.65))
    f.axes((), (), "day", "number of people", over=0.12)
    rows = school(990, 50)[::25]
    f.line(rows[:, 0], rows[:, 1], color=SUS, width=1.6)
    f.line(rows[:, 0], rows[:, 2], color=ILL, width=1.6)
    c.segment(f(17.5, 0), f(17.5, 500), color="mutedtext", width=0.8, dash="dashed")
    c.segment(f(0, 500), f(17.5, 500), color="mutedtext", width=0.8, dash="dashed")
    f.dot(17.5, 500, "ink", r=0.036)
    c.text((f(0, 0)[0] - 0.05, f(0, 500)[1]), "$N/R_0$", pos="left")
    f.say(12, 880, "$S$")
    f.say(26, 170, "$I$")
    x = f(50, 0)[0] + 0.07
    c.path([(x - 0.03, f(0, 5)[1]), (x + 0.03, f(0, 5)[1]), (x + 0.03, f(0, 200)[1]), (x - 0.03, f(0, 200)[1])], color="ink", width=0.8)
    c.text((x + 0.06, f(0, 105)[1]), "\\strut left over", pos="right")
    for k, (sign, words) in enumerate((("$S > N/R_0$", "the outbreak grows"), ("$S = N/R_0$", "the outbreak is at its peak"),
                                       ("$1 - z = e^{-R_0 z}$", "the share left at the end"))):
        yy = 0.72 - 0.27 * k
        c.text((1.75, yy), sign, pos="left")
        c.text((1.95, yy), "\\strut " + words, pos="right")
