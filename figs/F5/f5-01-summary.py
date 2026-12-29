"""F5, Chapter 1, fig:f5-01-summary (summary.md). How a model is made: six stations and the way back from the world to the
drawing."""

from _f5_01 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.9


def pill(c, x, y, words, wide, high=0.36):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, high / 2, color=None, fill=tint("accent", 0.84))
    lines(c, x, y + 0.0825 * (len(words) - 1), words)


@figure("f5-01-summary", size=(W, H), aspect="equal",
        alt="A loop of six stations: question, story, boxes and arrows, rule, run, compare with the world. From"
            " compare an arrow named mend leads back to boxes and arrows. In the middle stand the words describe,"
            " predict, explain.")
def summary(c):
    c.view(0, W, 0, H)
    pill(c, 0.6, 2.6, ["question"], 0.95)
    pill(c, 2.1, 2.6, ["story"], 0.8)
    pill(c, 4.25, 2.6, ["boxes and arrows"], 1.45)
    pill(c, 4.55, 1.35, ["rule"], 0.8)
    pill(c, 3.2, 0.3, ["run"], 0.8)
    pill(c, 1.05, 0.3, ["compare", "with the world"], 1.5, high=0.46)
    for p, q in (((1.1, 2.6), (1.67, 2.6)), ((2.53, 2.6), (3.5, 2.6)), ((4.4, 2.39), (4.53, 1.56)), ((4.35, 1.14), (3.55, 0.5)), ((2.77, 0.3), (1.83, 0.3))):
        c.arrow(p, q, width=1.3)
    c.spline([(1.05, 0.56), (1.3, 1.35), (2.2, 1.95), (3.55, 2.42)], color="ink", width=1.3, arrow="->")
    c.text((1.3, 1.62), "mend")
    lines(c, 3.05, 1.6, ["describe", "predict", "explain"], color="accent")
