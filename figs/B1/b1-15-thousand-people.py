"""B1, Chapter 15, fig:b1-15-thousand-people (section 6). One test, two groups of 1,000 people, made-up numbers (s = 0.90, c = 0.95)."""

from _b1_15 import PALE, say, w
from bhb.figlib import figure

W, H = w(1), 3.2
GAP, COLS = 0.076, 32


@figure("b1-15-thousand-people", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two fields of 1,000 small marks each. Left, the town: 2 open rings are ill people who are missed, 18 filled dots are ill people who are found, and 49 crosses are "
            "false alarms; the rest are pale dots. Under it stands: 67 alarms, 18 true. Right, the waiting room: 30 open rings, 270 filled dots and 35 crosses; the rest are "
            "pale dots. Under it stands: 305 alarms, 270 true.")
def people(a, b):
    for c, missed, found, false, words, cap in ((a, 2, 18, 49, "67 alarms, 18 true", "the town"), (b, 30, 270, 35, "305 alarms, 270 true", "the waiting room")):
        c.view(0, 2.55, 0, 2.80)
        x0, y0 = 1.275 - GAP * (COLS - 1) / 2, 2.74
        for k in range(1000):
            x, y = x0 + GAP * (k % COLS), y0 - GAP * (k // COLS)
            if k < missed:
                c.circle((x, y), 0.024, n=16, fill="white", color="accent", width=0.9)
            elif k < missed + found:
                c.circle((x, y), 0.030, n=16, fill="accent", color=None)
            elif k < missed + found + false:
                for s in (-1, 1):
                    c.segment((x - 0.024, y - 0.024 * s), (x + 0.024, y + 0.024 * s), color="ink", width=1.0)
            else:
                c.circle((x, y), 0.021, n=12, fill=PALE, color=None)
        say(c, 1.275, 0.16, words)
        c.caption = cap
