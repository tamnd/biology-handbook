"""E1, Chapter 5, fig:e1-05-before-after. Beak depth before and after the drought, an EXAMPLE with made-up birds. The
numbers of birds and the means are 642 birds with 9.42 mm and 85 survivors with 9.96 mm (Boag and Grant 1981, Table 1,
as printed again in BSCS 2017); the spread of 0.9 mm is worked out in ex:e1-05-shift. Each class holds the expected
share of a normal curve; no real bird is in this figure."""

import math

from _e1_05 import CODE, frame, slab, w  # noqa: F401
from bhb.figlib import figure, tint

EDGES = [6 + 0.5 * k for k in range(15)]
SD = 0.9


def classes(total, mean, limit=None):
    """`total` birds shared among the classes by the normal curve, rounded by the largest remainder; no class holds more
    than its limit."""
    def cdf(x):
        return 0.5 * (1 + math.erf((x - mean) / (SD * math.sqrt(2))))
    raw = [total * (cdf(b) - cdf(a)) for a, b in zip(EDGES, EDGES[1:])]
    n = [int(r) for r in raw]
    for k in sorted(range(len(raw)), key=lambda k: n[k] - raw[k])[:total - sum(n)]:
        n[k] += 1
    if limit:
        assert all(a <= b for a, b in zip(n, limit)), (n, limit)
    return n


BEFORE = classes(642, 9.42)
AFTER = classes(85, 9.96, BEFORE)


@figure("e1-05-before-after", size=(w(0.9), 3.5), panels=2, cols=1, aspect="auto", share=False,
        alt="Two histograms, one above the other, on the same axis of beak depth from 6 to 13 millimetres. The upper"
            " one, before, has tall bars that make a hill with its mean marked at 9.42 millimetres. The lower one,"
            " survivors, has much lower counts, and its hill has the mean marked at 9.96 millimetres, to the right of"
            " the first. The scale of the counts goes to 150 in the upper histogram and to 20 in the lower one.")
def before_after(a, b):
    for c, n, mean, top, name in ((a, BEFORE, 9.42, 150, "mean 9.42 mm"), (b, AFTER, 9.96, 20, "mean 9.96 mm")):
        for k, h in enumerate(n):
            if h:
                slab(c, EDGES[k], EDGES[k + 1], 0, h, tint("ink", 0.75))
        c.segment((mean, 0), (mean, 1.08 * top), color="accent", width=1.3, dash="dashed")
        c.text((mean, 1.05 * top), name, pos="right", gap=4, color="accent")
        frame(c, (6, 13), (0, top), "beak depth (mm)", "birds", xticks=range(6, 14),
              yticks=(0, top // 2, top), over=(0.03, 0.1),
              yticklabels=["0", "75", "150"] if top == 150 else ["0", "10", r"\phantom{}20"])
    a.caption = "before: 642 birds"
    b.caption = "survivors: 85 birds"
