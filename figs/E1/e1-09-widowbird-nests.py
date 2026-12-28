"""E1, Chapter 9, fig:e1-09-widowbird-nests (01-long-tailed-widowbird.md). Nests for each male before and after the treatment.
Data: Andersson 1982, Figure 1, with the counts of the single males."""

from _e1_09 import CODE, FAINT, PALE, WARM, bar_axis, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure

NAMES = ["shortened", "glued back", "not cut", "lengthened"]
BEFORE = [[3, 1, 1, 1, 0, 2, 1, 0, 3], [3, 3, 2, 2, 0, 1, 1, 0, 2], [6, 0, 0, 3, 2, 2, 0, 0, 0], [3, 1, 1, 5, 2, 1, 1, 0, 1]]
AFTER = [[0, 0, 2, 1, 0, 0, 0, 0, 1], [0, 0, 3, 2, 1, 1, 1, 0, 0], [3, 0, 0, 0, 1, 0, 0, 0, 0], [2, 2, 5, 4, 2, 2, 0, 0, 0]]


@figure("e1-09-widowbird-nests", size=(w(1), 2.75), panels=2, cols=2,
        alt="Two bar charts with the same upright axis, nests for each male, from 0 to 6. Before: shortened 1.33, glued back"
            " 1.56, not cut 1.44, lengthened 1.67. After: 0.44, 0.89, 0.44 and 1.89. Nine small dots on each bar show the"
            " single males.")
def nests(*panels):
    for a, data, cap, name in zip(panels, (BEFORE, AFTER), ("before the treatment", "in the month after"),
                                  ("nests for each male", "new nests for each male"), strict=True):
        sheet(a, 6.5, 6.0)
        a.caption = cap
        h = bar_axis(a, (0.6, 1.1, 6.4, 5.2), 6, 1, name)
        for i, group in enumerate(data):
            x = 1.35 + 1.43 * i
            mean = sum(group) / 9
            box(a, x - 0.62, h(0), x + 0.62, h(mean), fill=WARM if i == 3 else PALE)
            for v in set(group):
                n = group.count(v)
                for j in range(n):
                    a.circle((x + 0.17 * (j - (n - 1) / 2), h(v) + (0.0 if v else 0.09)), 0.075, color="ink", fill="white", width=0.8)
            words(a, x, 0.72 if i % 2 == 0 else 0.25, NAMES[i])
