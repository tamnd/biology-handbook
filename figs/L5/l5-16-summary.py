"""L5, Chapter 16, fig:l5-16-summary (summary.md). The volume as one day in the field, and under it what care asks for at each
step."""

from _l5_16 import PALE, boot, lines, person, put, tint, w
from _l5_16 import DARK, SKIN, WOOD
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W = w(1)


def card(c, x, y, wide, high, words, fill="white", color="ink"):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.06, color=color, width=0.9, fill=fill)
    lines(c, x, y + 0.165 * (len(words) - 1) / 2, words)


@figure("l5-16-summary", size=(W, 3.2), aspect="equal",
        alt="A page in two parts. At the top the volume as five boxes in a row with arrows: go out and write, chapters 1 to 4;"
            " name, chapters 5 to 11; count, chapters 12 and 13; ask, chapter 14; keep, chapter 15. Below them a red bar"
            " runs under all five: care, chapter 16, closer, stay or leave? From the bar lines lead to four boxes: the animal, turn"
            " back at the first alarm; the ground, stay on the path, stone back; the boots, look, wash, dry; the people, ask"
            " first, name them, share.")
def summary(c):
    c.view(0, W, 0.17, 3.37)
    xs = [0.56, 1.63, 2.63, 3.56, 4.58]
    wide = [1.04, 0.82, 0.88, 0.70, 1.06]
    top = [[r"\textbf{go out}", "and write", "1 to 4"], [r"\textbf{name}", "", "5 to 11"], [r"\textbf{count}", "", "12 and 13"], [r"\textbf{ask}", "", "14"],
           [r"\textbf{keep}", "the record", "15"]]
    for k in range(5):
        card(c, xs[k], 2.92, wide[k], 0.74, [t or "~" for t in top[k]])
        if k < 4:
            c.arrow((xs[k] + wide[k] / 2, 2.92), (xs[k + 1] - wide[k + 1] / 2, 2.92), color="ink", width=1.0)
    c.rounded_rect(0.04, 1.96, W - 0.04, 2.36, 0.06, color="accent", width=1.1, fill=tint("accent", 0.86))
    c.text((W / 2, 2.16), r"\strut \textbf{care}, at each step: go closer, stay, or leave?")
    for k in range(5):
        c.segment((xs[k], 2.36), (xs[k], 2.55), color="accent", width=1.2)
    low = [[r"\textbf{the animal}", "turn back at", "the first alarm"], [r"\textbf{the ground}", "on the path,", "stone put back"], [r"\textbf{the boots}", "look, wash,", "dry"],
           [r"\textbf{the people}", "ask, name,", "share"]]
    P = W / 4
    for k in range(4):
        x = P * (k + 0.5)
        c.segment((x, 1.78), (x, 1.96), color="accent", width=1.2)
        card(c, x, 1.02, P - 0.12, 1.52, [""], fill=PALE, color="muted")
        lines(c, x, 0.71, low[k])
    put(c, "pigeon-alert", P * 0.5, 0.99, 0.72).shadow(DARK)
    x, g = P * 1.5, 1.12
    c.polygon([(x - 0.5, g - 0.14), (x - 0.5, g), (x + 0.5, g), (x + 0.5, g - 0.14)], fill=tint(WOOD, 0.62), color=None)
    c.segment((x - 0.5, g), (x + 0.5, g), color="ink", width=0.8)
    c.polygon(sh.spline([(-0.36, 0.02), (-0.30, 0.17), (-0.05, 0.24), (0.22, 0.19), (0.36, 0.04), (0.28, -0.07), (0.0, -0.10), (-0.27, -0.06)], 8, closed=True) * 0.85 + (x, g),
              fill=tint("ink", 0.70), color="ink", width=0.8)
    boot(c, P * 2.5 - 0.3, 1.05, 0.6)
    person(c, P * 3.5 - 0.2, 0.93, 0.75, pose="stand")
    person(c, P * 3.5 + 0.2, 0.93, 0.72, pose="stand", flip=True, shirt=tint("plastid", 0.45), trousers=tint("ink", 0.45))
