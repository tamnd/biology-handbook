"""E1, Chapter 2, fig:e1-02-drop-a-premise. The lab with paper slips, played by the program with the rules of the lab,
five runs for each version. Simulated, not measured."""

from _e1_02 import CODE, frame, play, w  # noqa: F401
from bhb.figlib import figure

RUNS = {v: [play(v, seed) for seed in range(1, 6)] for v in "ABCD"}
assert all(run[-1] > 10 for run in RUNS["A"])
assert all(m == 5 for run in RUNS["B"] for m in run)
assert max(run[-1] for run in RUNS["D"]) > 8
NAMES = {"A": "all three premises", "B": "no variation", "C": "no inheritance", "D": "no link"}


@figure("e1-02-drop-a-premise", size=(w(1), 3.55), panels=4, cols=2, aspect="auto",
        alt="Four charts with the same axes: the mean number on the slips from 0 to 13 against rounds from 0 to 10. Each"
            " has a dashed line at 7, the largest number at the start. In chart a, all three premises, five red lines"
            " rise from 5 to between 10 and 12. In chart b, no variation, all lines lie on one flat line at 5. In chart c,"
            " no inheritance, five grey lines jump up and down close to 5. In chart d, no link, five grey lines wander,"
            " and one ends above 8 while the others stay lower.")
def drop(*panels):
    for i, (c, v) in enumerate(zip(panels, "ABCD")):
        frame(c, 0, 10.4, 0, 13, x="round" if i > 1 else None, y="mean number",
              xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 5, 10])
        c.segment((0, 7), (10.4, 7), color="ink", width=0.9, dash="dashed")
        for run in RUNS[v]:
            c.path(list(enumerate(run)), color="accent" if v == "A" else "muted", width=1.2)
        c.caption = NAMES[v]
    panels[0].text((7.0, 3.3), "largest at the start", pos="center", size="footnotesize")
    panels[0].arrow((8.6, 4.6), (8.6, 6.7), color="muted", width=0.8)
