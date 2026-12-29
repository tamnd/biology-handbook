"""L1, Chapter 15, fig:l1-15-carp-strip. What becomes of 100 kilocalories in a young carp, in four steps. Each square stands
for 10 kilocalories. Numbers of Ivlev after Lindeman (1942), rounded."""

from _l1_15 import CODE, carp, heat, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
EATEN, THROUGH, BURNED, BUILT = 1829, 454, 802, 573
assert EATEN == THROUGH + BURNED + BUILT
assert [round(100 * q / EATEN) for q in (THROUGH, BURNED, BUILT)] == [25, 44, 31]
FOOD = tint("membrane", 0.35)


def square(p, x, y, part=1.0, s=0.32):
    slab(p, x, x + s * part, y, y + s, FOOD, width=0.7)


@figure("l1-15-carp-strip", size=(w(1), 3.3), panels=4, cols=2, aspect="equal",
        alt="Four panels in two rows, each with the same carp in side view on pale water. Panel a: ten small brown "
            "squares of food in front of the mouth. Panel b: two and a half brown squares fall from the rear end of "
            "the fish towards the bottom. Panel c: red wavy arrows leave the fish, with the number 44. Panel d: the "
            "fish is a little larger, with a darker band along its back that marks the new part, with the number 31.")
def carp_strip(p1, p2, p3, p4):
    for p, name in zip((p1, p2, p3, p4), ("the meal", "undigested", "burned", "built")):
        p.view(-0.75, 7.15, 0, 3.7)
        p.polygon([(-0.75, 0), (7.15, 0), (7.15, 3.7), (-0.75, 3.7)], fill=tint("water", 0.88), color=None)
        p.caption = name
    carp(p1, 2.2, 1.9, 1.5)
    for k in range(10):
        square(p1, 4.35 + 0.4 * (k % 5), 1.95 - 0.42 * (k // 5))
    words(p1, 5.35, 2.75, "100 kcal")
    carp(p2, 3.6, 2.1, 1.5)
    for x, y, part in ((1.55, 1.05, 1), (1.05, 0.55, 1), (0.6, 1.0, 0.5)):
        square(p2, x, y, part)
    words(p2, 2.75, 0.62, "25 kcal")
    carp(p3, 3.0, 1.45, 1.5)
    for x, a in ((2.0, 100), (2.9, 90), (3.8, 80)):
        heat(p3, x, 2.45, 0.85, a, waves=2, amp=0.1, width=1.5)
    words(p3, 5.3, 2.9, "44 kcal", color="accent")
    carp(p4, 3.0, 1.75, 1.72, new=True)
    words(p4, 5.4, 2.9, "31 kcal")
