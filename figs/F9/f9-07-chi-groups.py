"""F9, Chapter 7, fig:f9-07-chi-groups. Fisher's groups again from the data set, and the chi-square law for 84."""

import math

from _f9_07 import CODE, chi, frame, rect, tables, w  # noqa: F401
from bhb.figlib import figure

GROUPS = [("F2", "3 to 1"), ("tests", "2 to 1"), ("two", "two characters"), ("three", "three characters"),
          ("gametes", "pollen and eggs"), ("plants", "single plants")]


def law(x, d):
    return math.exp((d / 2 - 1) * math.log(x) - x / 2 - (d / 2) * math.log(2) - math.lgamma(d / 2))


@figure("f9-07-chi-groups", size=(w(1), 2.75), panels=2, cols=2, ratios=[1.1, 0.9], aspect="auto",
        alt=("Panel a: for each of six groups a white bar for the mean of chi-square and a shorter red bar "
             "for the value from Mendel's counts. Panel b: a bell-shaped curve over the sum of chi-square "
             "with its top near 84. A red line stands at 41.6, far out in the thin left end."))
def groups(a, b):
    mean = dict.fromkeys(dict(GROUPS), 0)
    val = dict.fromkeys(dict(GROUPS), 0.0)
    for g, rows in tables().values():
        if g in mean:
            mean[g] += len(rows) - 1
            val[g] += chi(rows)
    assert sum(mean.values()) == 84 and abs(sum(val.values()) - 41.6055) < 0.001
    frame(a, 0, 28, 0.4, 6.6, x="$\\chi^2$, sum of the group", drop=0.24, xticks=[0, 10, 20], yticks=[], grid=False)
    for k, (g, name) in enumerate(GROUPS):
        y = 6 - k
        rect(a, 0, y + 0.02, mean[g], y + 0.34, fill="white", width=0.8)
        rect(a, 0, y - 0.32, val[g], y, fill="accent", width=0.8)
        a.text((0, y), "\\strut " + name, pos="left", size="footnotesize", gap=5)
    a.text((27.6, 5.6), "white: mean", pos="left", size="footnotesize")
    a.text((27.6, 4.75), "red: Mendel", pos="left", size="footnotesize", color="accent")
    a.caption = "the six groups"
    top = 0.036
    frame(b, 30, 140, 0, top, x="$\\chi^2$, sum of all", drop=0.24, xticks=[42, 84, 126], yticks=[], grid=False)
    b.path([(x, law(x, 84)) for x in range(30, 141)], color="ink", width=1.4)
    b.segment((84, 0), (84, law(84, 84)), color="muted", width=0.9, dash="dashed")
    s = sum(val.values())
    b.segment((s, 0), (s, 0.022), color="accent", width=1.8)
    b.text((s, 0.0247), "41.6", pos="center", size="footnotesize", color="accent")
    b.caption = "all together"
