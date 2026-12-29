"""E4, Chapter 3, fig:e4-03-dice-mounds (01-the-mounds-of-shark-bay.md). One run of each rule of lab:e4-03-dice-mounds, 30 grains
on 12 columns, from the random generator of Python with the seeds 5 (roll), 1 (stay) and 6 (hold). The runs are chosen so that
the difference of the tallest and the lowest column is the middle result of 10,000 runs of the rule."""

from _e4_03 import SAND, w
from bhb.figlib import figure

RUNS = [("roll", [3, 3, 4, 3, 3, 2, 2, 2, 2, 2, 2, 2]), ("stay", [5, 4, 1, 2, 2, 1, 3, 5, 0, 3, 2, 2]),
        ("hold", [0, 8, 0, 0, 10, 0, 0, 6, 0, 2, 0, 4])]
S = 0.128
assert all(sum(n) == 30 for _, n in RUNS)


@figure("e4-03-dice-mounds", size=(w(1), 1.75), panels=3,
        alt="Three rows of twelve columns, each built from 30 squares. Roll: columns of 2 to 4 squares, almost flat. Stay: 0 to 5 squares, uneven."
            " Hold: seven columns are empty and the others are 2, 4, 6, 8 and 10 squares high.")
def mounds(*cs):
    for c, (name, run) in zip(cs, RUNS):
        c.view(0, 1.68, 0, 1.42)
        x0 = (1.68 - 12 * S) / 2
        for k, n in enumerate(run):
            for j in range(n):
                c.polygon([(x0 + S * k, 0.05 + S * j), (x0 + S * (k + 1), 0.05 + S * j), (x0 + S * (k + 1), 0.05 + S * (j + 1)), (x0 + S * k, 0.05 + S * (j + 1))],
                          fill=SAND, color="ink", width=0.5)
        c.segment((x0 - 0.04, 0.05), (x0 + 12 * S + 0.04, 0.05), color="ink", width=1.4)
        c.caption = f"{name}: difference {max(run) - min(run)}"
