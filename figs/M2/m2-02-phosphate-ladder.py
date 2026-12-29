"""M2, Chapter 2, fig:m2-02-phosphate-ladder (section 5). Five givers of phosphate at their heights."""

from _m2_02 import Plot, coin, inch, phosphate, say, w
from bhb.figlib import figure

W, H = w(1), 3.5
P = Plot((0.50, 0.14, 5.2, 3.12), (0, 1), (0, 70))
STEPS = [("phosphoenolpyruvate", 61.9), ("1,3-bisphosphoglycerate", 49.4), ("phosphocreatine", 43.1), ("ATP", 30.5), ("glucose 6-phosphate", 13.8)]
DROP = [3.52, 3.80, 4.08]


@figure("m2-02-phosphate-ladder", size=(W, H), aspect="equal",
        alt="A ladder with a scale from 0 to 70 kilojoules per mole at the left. Five steps stand at their heights, each with a small disc marked P: phosphoenolpyruvate at "
            "61.9, 1,3-bisphosphoglycerate at 49.4, phosphocreatine at 43.1, ATP at 30.5 with its coin of three dots, and glucose 6-phosphate at 13.8. Three arrows come "
            "down from the upper steps to the step of ATP, and one arrow goes down from ATP to glucose 6-phosphate.")
def ladder(c):
    c.view(0, W, 0, H)
    inch(c)
    x0, x1 = 0.86, 4.62
    for y in range(0, 71, 10):
        a = P(0, y)
        c.path([a, (a[0] - 0.05, a[1])], color="ink", width=0.8)
        c.label((a[0] - 0.05, a[1]), f"{y}", pos="left", gap=3)
    c.path([P(0, 0), P(0, 70)], color="ink", width=1.0)
    say(c, 0.06, 3.38, "free energy set free, kJ/mol", pos="right", gap=0)
    for words, y in STEPS:
        h = P(0, y)[1]
        mid = words == "ATP"
        c.path([(x0, h), (x1, h)], color="accent" if mid else "ink", width=2.6 if mid else 1.8)
        c.label((x1 + 0.06, h), f"{y}", pos="right", gap=0, color="accent" if mid else "ink")
        phosphate(c, (x0 + 0.17, h + 0.125), r=0.09)
        if mid:
            coin(c, (x0 + 0.44, h + 0.115), n=3, r=0.08, word=None)
        say(c, x0 + (0.60 if mid else 0.33), h + 0.115, words, pos="right", gap=0)
    top = P(0, 30.5)[1]
    for x, (_, y) in zip(DROP, STEPS[:3], strict=True):
        c.arrow((x, P(0, y)[1] - 0.02), (x, top + 0.03), color="accent", width=1.5)
    c.arrow((3.80, top - 0.03), (3.80, P(0, 13.8)[1] + 0.03), color="accent", width=1.5)
