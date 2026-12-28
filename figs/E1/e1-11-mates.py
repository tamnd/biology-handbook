"""E1, Chapter 11, fig:e1-11-mates (04-workers-and-queens.md). What a worker shares with others in the nest, by the
number of mates of the queen (prop:e1-11-mates)."""

from _e1_11 import CODE, FAINT, frame, sheet, w, words, workers  # noqa: F401
from bhb.figlib import figure


@figure("e1-11-mates", size=(w(0.95), 7.4 / 2.54), aspect="equal",
        alt="A graph with the number of mates of the queen from 1 to 12 on the horizontal axis and relatedness to a"
            " worker from 0 to 0.8 on the vertical axis. A row of filled dots falls from 0.75 at one mate to 0.5 at two"
            " and 0.29 at twelve; it is marked sisters. A row of open dots falls from 0.375 at one mate to 0.25 at two"
            " and 0.15 at twelve; it is marked sons of other workers. Two level dashed lines mark own young at one half"
            " and brothers at one quarter. A vertical band marks about ten mates, the honeybee.")
def mates(c):
    assert [round(workers(m), 2) for m in (1, 2, 10, 12)] == [0.75, 0.5, 0.3, 0.29]
    assert workers(2) / 2 == 0.25 and workers(1) / 2 == 0.375 and round(workers(12) / 2, 2) == 0.15
    sheet(c, 12.75, 7.4)
    at = (0.9, 1.15, 12.4, 6.5)
    xr, yr = (0.4, 12.6), (0, 0.8)

    def x(m):
        return at[0] + (at[2] - at[0]) * (m - xr[0]) / (xr[1] - xr[0])

    c.polygon([(x(8.85), at[1]), (x(11.15), at[1]), (x(11.15), at[3]), (x(8.85), at[3])], fill=FAINT, color=None)
    f = frame(c, xr, yr, at, list(range(1, 13)), [0, 0.2, 0.4, 0.6, 0.8], xname="number of mates of the queen",
              yname="relatedness to a worker")
    for v in (0.5, 0.25):
        c.segment(f(xr[0], v), f(xr[1], v), width=1.0, dash="dashed")
    words(c, *f(6.4, 0.555), "own young")
    words(c, *f(12.6, 0.205), "brothers", pos="left")
    for half, hollow in ((1, False), (2, True)):
        c.path([f(m, workers(m) / half) for m in range(1, 13)], color="accent", width=0.6)
        for m in range(1, 13):
            c.circle(f(m, workers(m) / half), 0.1, fill="white" if hollow else "accent", color="accent", width=1.2)
    words(c, *f(2.3, 0.62), "sisters", pos="right", color="accent")
    words(c, *f(4.7, 0.115), "sons of other workers", color="accent")
    words(c, *f(10.0, 0.74), "honeybee")
