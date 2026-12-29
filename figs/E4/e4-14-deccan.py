"""E4, Chapter 14, fig:e4-14-deccan (05-lava-steps-in-india.md). Four readings of the lavas of India laid against the impact: Schoene 2015, Sprain 2019,
Hull 2020 and Renne 2013. Row 3 has no exact ends in the abstract, so its bar is hollow with a dashed edge."""

from _e4_14 import box, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1
X0, K = 3.02, 0.0036            # the place of the impact, and inches for a thousand years


def at(t):
    return X0 + K * t


@figure("e4-14-deccan", size=(W, H), aspect="equal",
        alt="Four rows across a vertical line marked impact. Row 1, main lavas by the zircon clock: a bar from 250,000 years before the line to 500,000 years after. Row 2, lava by the argon "
            "clock in quarters: one quarter before the line and three after. Row 3, warming gas: a hollow bar that begins and ends before the line. Row 4, the loss of species: a narrow mark "
            "on the line.")
def deccan(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.5), (X0, 2.78), color="accent", width=1.6)
    say(c, X0, 2.94, "impact", color="accent")
    say(c, X0 - 0.4, 2.94, "before", pos="left", color="mutedtext")
    say(c, X0 + 0.4, 2.94, "after", pos="right", color="mutedtext")
    lava, half = tint("ink", 0.5), 0.13
    for y, words in ((2.5, ["main lavas,", "zircon clock"]), (1.95, ["lava in quarters,", "argon clock"]), (1.4, ["gas that warmed,", "carbon and models"]), (0.85, ["loss of species,", "argon clock"])):
        say(c, 0.05, y + 0.08, words, pos="right")
    box(c, at(-250), 2.5 - half, at(500), 2.5 + half, lava)
    step = 0.5
    for k in (-1, 0, 1, 2):
        box(c, X0 + step * k + 0.03, 1.95 - half, X0 + step * (k + 1) - 0.03, 1.95 + half, tint("ink", 0.7))
    y = 1.4
    c.path([(at(-280), y - half), (at(-60), y - half), (at(-60), y + half), (at(-280), y + half)], color="ink", width=1.1, dash="dashed", closed=True)
    box(c, at(-32), 0.85 - half, at(32), 0.85 + half, "accent")
    c.segment((X0, 0.5), (X0, 2.78), color="accent", width=1.6)
    c.segment((at(-300), 0.5), (at(540), 0.5), color="ink", width=1.0)
    for t, s in ((-250, "250"), (0, "0"), (250, "250"), (500, "500")):
        c.segment((at(t), 0.46), (at(t), 0.54), color="ink", width=1.0)
        say(c, at(t), 0.33, s)
    say(c, at(120), 0.12, "thousand years from the impact")
