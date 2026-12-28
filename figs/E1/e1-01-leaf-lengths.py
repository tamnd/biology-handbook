"""E1, Chapter 1, fig:e1-01-leaf-lengths. A simulated result of lab:e1-01-two-kinds-of-spread: the lengths of 25 leaves
of one plant, and of one leaf from each of 25 plants. The numbers are made up (two draws of a computer from bell curves
with means of 60 and 61 mm and standard deviations of 5 and 10 mm)."""

from _e1_01 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

ONE = [53, 53, 54, 54, 54, 55, 56, 57, 57, 58, 58, 58, 60, 61, 61, 62, 62, 63, 63, 65, 65, 66, 67, 68, 70]
MANY = [45, 45, 47, 50, 50, 51, 54, 56, 56, 57, 58, 60, 61, 62, 63, 65, 65, 65, 70, 72, 73, 73, 74, 76, 77]


@figure("e1-01-leaf-lengths", size=(w(1), 2.75), panels=2, cols=2, aspect="auto",
        alt="Two bar graphs of the number of leaves in each 5 millimetre class of length, from 40 to 80 millimetres. On"
            " the left, for 25 leaves of one plant, the bars stand between 50 and 75 millimetres and are highest from"
            " 55 to 65. On the right, for one leaf from each of 25 plants, the bars spread from 45 to 80 millimetres"
            " with no single peak.")
def leaf_lengths(a, b):
    for p, data, cap in ((a, ONE, "25 leaves, one plant"), (b, MANY, "25 leaves, 25 plants")):
        p.axes(40, 84, 0, 8, xlabel="", ylabel="", xticks=[40, 50, 60, 70, 80], yticks=[2, 4, 6, 8], origin=(40, 0),
               zero="", over=0.01)
        for lo in range(40, 80, 5):
            n = sum(lo <= v < lo + 5 for v in data)
            if n:
                bar(p, lo + 2.5, 0, n, 5, fill=tint("accent", 0.35))
        p.text((60, -1.75), "leaf length (mm)", pos="center")
        p.text((40, 8.9), "leaves", pos="center")
        p.caption = cap
