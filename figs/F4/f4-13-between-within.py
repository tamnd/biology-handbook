"""F4, Chapter 13, fig:between-within. Two panels of four groups each. On the left the treatments do nothing, so the
group means sit close, no wider than the within-group scatter. On the right the treatments act, so the means spread
apart while the within-group scatter stays the same.
"""

from _f4_13 import CODE, groups, w  # noqa: F401
from _f4_page import page, plot
from bhb.figlib import figure

ALT = ("Two panels, each with four columns of points up one scale of height in centimetres and a line at each group"
       " mean. The left panel, headed no effect, has the four group means sitting close together near fifteen, no"
       " further apart than the spread of points inside one group. The right panel, headed an effect, has the same"
       " tight within-group spread but the four group means pulled far apart, climbing from twelve to twenty-one."
       " The within-group spread is about the same in both panels; only the between-group spread has grown.")

LEFT = [
    [13, 14, 15, 15, 16],      # mean 14.6
    [14, 15, 15, 16, 17],      # mean 15.4
    [13, 14, 15, 16, 16],      # mean 14.8
    [13, 15, 15, 16, 17],      # mean 15.2
]
RIGHT = [
    [10, 11, 12, 13, 14],      # mean 12
    [13, 14, 15, 16, 17],      # mean 15
    [16, 17, 18, 19, 20],      # mean 18
    [19, 20, 21, 22, 23],      # mean 21
]
SIZE = (w(1.0), 3.1)


@figure("f4-13-between-within", size=SIZE, panels=2, cols=2, alt=ALT)
def between_within(left, right):
    for c, data, cap in ((left, LEFT, "no effect"), (right, RIGHT, "an effect")):
        wid, hei = page(c, (SIZE[0] - 0.2) / 2, SIZE[1] - 0.24)
        f = plot(c, (0.4, 4.6), (8, 24), (0.35, 0.28, wid - 0.05, hei - 0.34), ylabel="height / cm",
                 yticks=(10, 15, 20))
        groups(f, data)
        c.text(((0.35 + wid) / 2, 0.12), "the four groups", color="muted")
        c.caption = cap
