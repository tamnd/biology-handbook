"""F6, Chapter 9, fig:f6-09-score-ruler (03-a-letter-for-a-doubt.md). The sign, the score and the chance on one ruler."""

from _f6_09 import CASE, FAINT, cell, code, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.00
Y = 1.98


def at(score):
    return 1.02 + score * 0.098


@figure("f6-09-score-ruler", size=(W, H), aspect="equal",
        alt="A ruler with the scores 0, 10, 20, 30 and 40. Above each stands a sign: an exclamation mark, a plus, the digit 5, a question mark and the letter I. Below each stands the chance of a wrong letter: 1, 1 in 10, 1 in 100, 1 in 1,000 and 1 in "
            "10,000. Under the scores 10, 20 and 30 a field of 10, 100 and 1,000 dots has one red dot each. Under 0 stands one red dot. Under 40 stands a grey square with a red point that can hardly be seen.")
def ruler(c):
    c.view(0, W, 0, H)
    c.segment((at(0) - 0.10, Y), (at(41), Y), color="ink", width=1.1)
    for s in range(0, 42):
        big = s % 10 == 0
        c.segment((at(s), Y - (0.07 if big else 0.035)), (at(s), Y), color="ink", width=1.0 if big else 0.6)
    odds = ("1", "1 in 10", "1 in 100", "1 in 1,000", "1 in 10,000")
    for k, s in enumerate(range(0, 41, 10)):
        cell(c, at(s), 2.74, 0.25, chr(33 + s), width=1.0)
        c.arrow((at(s), 2.58), (at(s), 2.02), color="muted", width=0.8)
        say(c, at(s), Y - 0.19, str(s))
        say(c, at(s), 1.36, odds[k], color="accent")
    say(c, 0.04, 2.74, "sign", pos="right")
    say(c, 0.04, Y - 0.19, "score", pos="right")
    say(c, 0.04, 1.36, "chance", pos="right", color="accent")

    def field(x, y, cols, rows, side, r):
        dx, dy = side / cols, (side if rows > 2 else 0.24) / rows
        bad = (cols * 2 // 3, rows // 3)
        for i in range(cols):
            for j in range(rows):
                p = (x - side / 2 + (i + 0.5) * dx, y + (j + 0.5 - rows / 2) * dy)
                if (i, j) != bad:
                    c.circle(p, r, n=10, fill=CASE, color=None)
        c.circle((x - side / 2 + (bad[0] + 0.5) * dx, y + (bad[1] + 0.5 - rows / 2) * dy), r * 1.25, n=14, fill="accent", color=None)
    y = 0.66
    c.circle((at(0), y), 0.075, n=30, fill="accent", color=None)
    field(at(10), y, 5, 2, 0.60, 0.045)
    field(at(20), y, 10, 10, 0.80, 0.030)
    field(at(30), y, 40, 25, 0.86, 0.0085)
    c.polygon([(at(40) - 0.43, y - 0.43), (at(40) + 0.43, y - 0.43), (at(40) + 0.43, y + 0.43), (at(40) - 0.43, y + 0.43)], fill=CASE, color=None)
    c.circle((at(40) + 0.12, y - 0.14), 0.010, n=10, fill="accent", color=None)
    say(c, 0.04, y, "picture", pos="right")
