"""L1, Chapter 3, fig:l1-03-two-winters (03-the-coldest-night.md). Two winters of 30 nights with made-up numbers. Both have the mean 7."""

from _l1_03 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

STEADY = [7, 8, 6, 7, 9, 8, 6, 5, 7, 8, 7, 6, 8, 9, 7, 6, 5, 6, 7, 8, 9, 7, 6, 8, 7, 6, 5, 7, 8, 7]
FREEZE = [8, 7, 8, 9, 8, 7, 8, 9, 11, 9, 8, 7, 7, 8, 9, 8, 7, 1, -6, -1, 7, 8, 7, 8, 9, 10, 8, 7, 7, 7]
assert sum(STEADY) == sum(FREEZE) == 210 and min(STEADY) == 5 and max(STEADY) == 9
assert len(STEADY) == len(FREEZE) == 30 and max(FREEZE) == 11 and sum(t < -4 for t in FREEZE) == 1 and min(FREEZE) == -6 and sum(t < 7 for t in FREEZE) == 3


@figure("l1-03-two-winters", size=(w(1), 2.7), panels=2, cols=2, aspect="auto",
        alt="Two charts side by side with the same axes. Across: 30 nights. Up: lowest temperature of the night, from minus 8 to 14 degrees Celsius. A dashed line lies at minus 4 degrees and is "
            "named leaves freeze. In chart a, a steady winter, the dots stay between 5 and 9 degrees. In chart b, a winter with one hard freeze, most dots lie between 7 and 11 degrees, and "
            "three dots fall steeply, the lowest to minus 6 degrees, below the dashed line. A thin line marks the same mean of 7 degrees in both charts.")
def two_winters(a, b):
    for p, nights in ((a, STEADY), (b, FREEZE)):
        frame(p, (0, 31), (-8, 14), "night", "lowest temperature (°C)", xticks=(1, 10, 20, 30), yticks=(-8, -4, 0, 4, 8, 12))
        p.segment((0, 7), (31, 7), color="muted", width=0.7)
        p.segment((0, -4), (31, -4), color="water", width=1.1, dash="dashed")
        for k, t in enumerate(nights):
            p.point((k + 1, t), color="accent", r=2.0)
        p.text((0.8, -4), "leaves freeze", pos="above right", gap=1.5)
        p.text((0.8, 2.9), "mean 7 °C", pos="right", gap=1, color="mutedtext")
    a.caption = "a steady winter"
    b.caption = "one hard freeze"
