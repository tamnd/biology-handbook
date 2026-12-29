"""F6, Chapter 16, fig:f6-16-notebooks. What was left of 22,578 notebooks at each step of a second run."""

from _f6_16 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
STEPS = [("written in Python", 22578), ("list what they need", 15817), ("all of it can be had", 10388), ("run without an error", 1203), ("give the same result", 879)]
LEFT, LONG = 1.72, 2.95


@figure("f6-16-notebooks", size=(W, H), aspect="equal",
        alt="Five bars that become shorter from top to bottom: 22,578 notebooks were written in Python, 15,817 list "
            "what they need, for 10,388 all of it can be had, 1,203 run without an error, and 879 give the same result.")
def notebooks(c):
    c.view(0, W, 0, H)
    for i, (words, n) in enumerate(STEPS):
        y = 2.30 - 0.51 * i
        long = LONG * n / STEPS[0][1]
        last = i == 4
        say(c, LEFT - 0.10, y + 0.15, words, pos="left")
        c.polygon([(LEFT, y), (LEFT + long, y), (LEFT + long, y + 0.30), (LEFT, y + 0.30)], fill=tint("series1", 0.35 if not last else 0.0), color="series1", width=0.8)
        say(c, LEFT + long + 0.08, y + 0.15, f"{n:,}", pos="right")
    c.segment((LEFT, 0.16), (LEFT, 2.70), color="ink", width=1.0)
