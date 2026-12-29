"""F6, Chapter 3, fig:f6-03-sum-boxes (04-count-and-add-in-a-loop.md). The box sum over the first four beans, emptied once
and emptied in each round. The masses are those of the rule 200 + seed*93%301."""

from _f6_03 import bean, box, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.10
MASS = [200 + s * 93 % 301 for s in range(4)]
X = [2.02, 2.95, 3.88, 4.81]


@figure("f6-03-sum-boxes", size=(W, H), aspect="equal",
        alt="Two rows of boxes, each with four rounds from left to right. Above the rows stand the four beans with their masses 200, 293, 386 and 479. In the upper row, emptied once, before the loop, the box sum holds 200, then 493, then "
            "879, then 1358. In the lower row, emptied in each round, the box sum holds 200, then 293, then 386, then 479, which is only the last bean.")
def boxes(c):
    c.view(0, W, 0, H)
    say(c, 0.08, 2.52, "bean", pos="right")
    total = 0
    for i, (x, m) in enumerate(zip(X, MASS)):
        bean(c, x, 2.52, 0.40 * (m / 350) ** 0.6, 12)
        say(c, x, 2.17, f"{m} mg")
        head(c, x, 2.96, f"round {i + 1}")
        total += m
        box(c, x, 1.46, 0.60, 0.32, str(total), fill=tint("water", 0.80) if i == 3 else "white")
        box(c, x, 0.44, 0.60, 0.32, str(m), fill=tint("accent", 0.80) if i == 3 else "white")
        if i:
            for y in (1.46, 0.44):
                c.arrow((X[i - 1] + 0.34, y), (x - 0.34, y), width=1.1)
    c.segment((0.08, 1.94), (W - 0.08, 1.94), color="light", width=0.6)
    c.segment((0.08, 0.92), (W - 0.08, 0.92), color="light", width=0.6)
    for y, words, good in ((1.46, "emptied once,", "before the loop"), (0.44, "emptied", "in each round")):
        c.text((0.08, y + 0.20), r"\strut\texttt{sum}", pos="right")
        say(c, 0.08, y, words, pos="right")
        say(c, 0.08, y - 0.18, good, pos="right")
