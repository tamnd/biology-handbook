"""F9, Chapter 12, fig:f9-12-summary (summary.md). From one person who knows to many who have it."""

from _f9_12 import FAINT, SHADE, head, lines, say, w
from bhb.figlib import figure

W, H = w(1), 2.55
STEPS = [(["somebody", "knows"], ["Onesimus,", "before 1716"]), (["somebody", "writes it"], ["Mather's", "letter, 1716"]), (["somebody", "tests it"], ["Boylston's count,", "6 of 280"]),
         (["many", "make it"], ["crystals,", "1972 and 1973"]), (["many", "have it"], ["246 cases,", "Vietnam, 2025"])]


@figure("f9-12-summary", size=(W, H), aspect="equal",
        alt="A path of five steps from left to right: somebody knows; somebody writes it down; somebody tests it; many make it; many have it. Under each step stands an example: "
        "Onesimus, before 1716; Mather's letter, 1716; Boylston's count, 6 of 280; crystals, 1972 and 1973; 246 cases in Vietnam, 2025. An arrow leads back from the last "
        "step to the first with the question: who is named, who was asked, who has a share?")
def summary(c):
    c.view(0, W, 0, H)
    y, half, wide = 2.18, 0.30, 0.86
    xs = [0.52 + 1.0625 * k for k in range(5)]
    for k, (x, (name, example)) in enumerate(zip(xs, STEPS)):
        c.rounded_rect(x - wide / 2, y - half, x + wide / 2, y + half, 0.05, fill=SHADE if k in (0, 4) else FAINT, color="ink", width=1.1)
        for j, t in enumerate(name):
            head(c, x, y + 0.09 - 0.18 * j, t)
        lines(c, x, y - half - 0.15, example, step=0.17)
        if k < 4:
            c.arrow((x + wide / 2 + 0.01, y), (xs[k + 1] - wide / 2 - 0.01, y), color="ink", width=1.3)
    low = 0.62
    c.path([(xs[4], 1.30), (xs[4], low), (xs[0], low)], color="accent", width=1.5)
    c.arrow((xs[0], low), (xs[0], 1.30), color="accent", width=1.5)
    say(c, W / 2, low + 0.16, "who is named, who was asked, who has a share?")
    say(c, W / 2, low - 0.17, "the question that leads back", color="muted")
