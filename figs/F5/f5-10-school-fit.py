"""F5, Chapter 10, fig:f5-10-school-fit (05-a-good-fit-and-a-wrong-forecast.md). The boys in bed with the best curve of the
model, and the number of boys ever ill: the count and the model."""

from _f5_10 import CODE, ILL, Plot, beds, final, sir, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.6
BETA, GAMMA, FIRST = 1.788, 0.4557, 2.09          # least squares on the 14 numbers, N = 763


@figure("f5-10-school-fit", size=(W, H), aspect="equal",
        alt="Panel a: boys in bed on 14 days as dots: 3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14, 4. A curve of"
            " the model runs close to them, with a top of about 300 on day 5 to 6. Panel b: two bars for boys ever ill."
            " The count is 512 of 763 and the model gives 747.")
def school_fit(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.49), "\\strut (a)~boys in bed", pos="right")
    f = Plot(c, (0, 14), (0, 310), (0.45, 0.5, 3.05, 2.1))
    f.axes((0, 2, 4, 6, 8, 10, 12, 14), (0, 100, 200, 300), "day (day 0 is 22 January 1978)")
    rows = sir(BETA, GAMMA, 763 - FIRST, FIRST, 14, n=763.0)[::10]
    f.line(rows[:, 0], rows[:, 2], color=ILL, width=1.5)
    for k, n in enumerate(beds()):
        f.dot(k, n, "ink", r=0.036)
    f.line((8.1, 8.75), (235, 235), color=ILL, width=1.5)
    f.say(8.9, 235, "model")
    f.dot(8.4, 285, "ink", r=0.036)
    f.say(8.9, 285, "count")
    c.text((3.4, 2.49), "\\strut (b)~boys ever ill", pos="right")
    g = Plot(c, (0, 2), (0, 800), (3.85, 0.5, 5.15, 2.1))
    model = 763 * final(BETA / GAMMA)
    g.axes((), (0, 200, 400, 600), "", over=0.06)
    c.segment(g(0, 763), g(2, 763), color="mutedtext", width=0.8, dash="dashed")
    c.text((g(0, 763)[0] - 0.05, g(0, 763)[1]), "763", pos="left")
    for x, n, fill, words in ((0.5, 512, "ink", "count"), (1.5, model, tint(ILL, 0.35), "model")):
        c.polygon([g(x - 0.3, 0), g(x + 0.3, 0), g(x + 0.3, n), g(x - 0.3, n)], fill=fill, color=None)
        c.text((g(x, 0)[0], 0.36), "\\strut " + words)
        c.text((g(x, 0)[0], g(0, n)[1] - 0.12), f"{n:.0f}", color="white" if fill == "ink" else "ink")
