"""L1, Chapter 13, fig:l1-13-lottery-runs (06-the-lottery-of-the-forest.md). Two forests of 500 trees in which each death and each birth is drawn by lot.

The run is made here, with the random numbers of Python and the seeds 1 and 2: ten species with 50 trees each; at each step one tree dies and one of the other 499 is the parent of the tree that follows; five deaths a year."""

import random

from _l1_13 import CODE, chart, w  # noqa: F401
from bhb.figlib import figure

J, KINDS, YEARS, STEP = 500, 10, 20000, 100
SHOW = {4: ("accent", "A"), 5: ("ink", "B")}


def forest(seed):
    r = random.Random(seed)
    trees = [k // (J // KINDS) for k in range(J)]
    count = [J // KINDS] * KINDS
    out = [list(count)]
    for s in range(1, YEARS * J // 100 + 1):
        d, p = r.randrange(J), r.randrange(J - 1)
        p += p >= d
        a, b = trees[d], trees[p]
        trees[d] = b
        count[a] -= 1
        count[b] += 1
        if s % (STEP * J // 100) == 0:
            out.append(list(count))
    return out


RUNS = [forest(1), forest(2)]
assert [sum(n > 0 for n in r[-1]) for r in RUNS] == [3, 3]
assert [(r[-1][4], r[-1][5]) for r in RUNS] == [(302, 0), (100, 325)]


@figure("l1-13-lottery-runs", size=(w(1), 2.7), panels=2, cols=2, aspect="auto",
        alt="Two graphs side by side, forest 1 and forest 2. Years from 0 to 20,000 along the bottom, trees of one species from 0 to 400 up the side. Ten lines start together at 50 trees and wander up and down. In both forests seven lines reach"
            " zero and three are left. In forest 1 the species A ends highest, with 302 trees, and B is lost near year 16,000. In forest 2 the species B ends highest, with 325 trees, and A has 100.")
def lottery(p1, p2):
    for p, run, name in zip((p1, p2), RUNS, ("forest 1", "forest 2")):
        chart(p, (0, 20000), (0, 400), "years", "trees of one species", (0, 10000, 20000), (0, 100, 200, 300, 400), xlabels=["0", "10{,}000", "20{,}000"], over=(600, 12))
        for k in [k for k in range(KINDS) if k not in SHOW] + list(SHOW):
            pts = [(i * STEP, r[k]) for i, r in enumerate(run)]
            end = next((i for i, q in enumerate(pts) if q[1] == 0), len(pts) - 1)
            p.path(pts[:end + 1], color=SHOW[k][0] if k in SHOW else "muted", width=1.3 if k in SHOW else 0.6)
        p.caption = name
    p1.text((15400, 300), "A", color="accent")
    p1.text((16700, 28), "B")
    p2.text((15800, 60), "A", color="accent")
    p2.text((6500, 212), "B")
