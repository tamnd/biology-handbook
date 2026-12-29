"""F7, Chapter 11, fig:f7-11-out-of-step. (a) The share of a cluster that is in step, worked out from the measured rates of 2009.
(b) Wrong letters in each 1,000 of the yeast reads, round by round, from data/F7/yeast-two-reads/extract/rounds.csv."""

import numpy as np
from _f7_11 import CODE, head, inch, lines, say, table  # noqa: F401
from bhb.figlib import figure


def frame(c, x0, y0, wide, high, xs, ys, xmax, ymax):
    c.polyline([(x0, y0 + high), (x0, y0), (x0 + wide, y0)], color="ink", width=0.9)
    for v in xs:
        c.tick((x0 + wide * v / xmax, y0), (0, 1))
        say(c, x0 + wide * v / xmax, y0 - 0.15, str(v))
    for v in ys:
        c.tick((x0, y0 + high * v / ymax), (1, 0))
        say(c, x0 - 0.07, y0 + high * v / ymax, str(v), pos="left", gap=0)


@figure(
    "f7-11-out-of-step",
    size=(5.29, 3.5),
    alt=(
        "(a) Two falling curves of the share of copies in step, in percent, against the round. The older chemistry falls to 24 at "
        "round 100, the newer one to 40. (b) Wrong letters per 1,000 against the round for the yeast reads. The curve falls from 8 "
        "at round 1 to about 0.5 at round 20, then climbs slowly to 2 at round 149. At round 83 one point stands far above, at 11."
    ))
def out_of_step(c):
    inch(c)
    wide, high = 2.02, 2.35
    head(c, 0, 3.42, "(a)~In step, \\%", pos="right", gap=0)
    frame(c, 0.36, 0.55, wide, high, (0, 50, 100, 150), (0, 50, 100), 150, 100)
    n = np.arange(0, 151, 3)
    for share, color, dash in ((0.991, "series1", "solid"), (0.986, "series2", "dashed")):
        c.polyline(np.stack([0.36 + wide * n / 150, 0.55 + high * share ** n], axis=1), color=color, width=2.0, dash=dash)
    lines(c, (0.36 + wide * 0.45, 0.55 + high * 0.74), "newer", pos="right", gap=0, color="series1")
    lines(c, (0.47, 0.55 + high * 0.2), "older", pos="right", gap=0, color="series2")
    say(c, 0.36 + wide / 2, 0.12, "round")
    x0 = 3.05
    head(c, 2.78, 3.42, "(b)~Wrong in 1,000", pos="right", gap=0)
    frame(c, x0, 0.55, wide, high, (0, 50, 100, 150), (0, 5, 10), 150, 12)
    rows = table("rounds.csv")
    for r in rows:
        k, v = int(r["round"]), 1000 * int(r["wrong"]) / int(r["compared"])
        c.circle((x0 + wide * k / 150, 0.55 + high * v / 12), 0.021, fill="series2" if k == 83 else "series1", color=None, n=24)
    c.circle((x0 + wide * 83 / 150, 0.55 + high * 11.28 / 12), 0.06, color="series2", width=1.2)
    lines(c, (x0 + wide * 83 / 150 - 0.1, 0.55 + high * 11.2 / 12), "round 83", pos="left", gap=0, color="series2")
    say(c, x0 + wide / 2, 0.12, "round")
