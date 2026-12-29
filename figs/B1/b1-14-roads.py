"""B1, Chapter 14, fig:b1-14-roads (05-roads-from-one-person-to-the-next.md). Six roads between two people, each with the bar that blocks it."""

from _b1_14 import PALE, bar, box, person, say, w
from bhb.figlib import figure

W, H = w(1), 3.12
ROADS = [("hands and things", "soap"), ("breath and air", "fresh air and a mask"), ("water and food", "clean water and cooking"), ("insects", "a net"),
         ("blood", "tested blood, clean needles"), ("mother to child", "test and care in pregnancy")]


@figure("b1-14-roads", size=(W, H), aspect="equal",
        alt="Two persons stand at the left and the right edge. Between them run six roads, one below the other, and on each road stands a bar that blocks it. The roads and their blocks are: "
            "hands and things, blocked by soap; breath and air, blocked by fresh air and a mask; water and food, blocked by clean water and cooking; insects, blocked by a net; blood, "
            "blocked by tested blood and clean needles; mother to child, blocked by a test and care in pregnancy.")
def roads(c):
    c.view(0, W, 0, H)
    person(c, 0.34, 0.52, 1.85)
    person(c, W - 0.34, 0.52, 1.85)
    x0, x1, xb = 0.74, W - 0.74, 2.40
    for k, (road, block) in enumerate(ROADS):
        y = H - 0.44 - 0.49 * k
        box(c, x0, y - 0.05, x1, y + 0.05, fill=PALE, color=None)
        c.arrow((x0 + 0.04, y), (xb - 0.10, y), width=1.4)
        bar(c, xb, y + 0.08, 0.34)
        say(c, (x0 + xb) / 2 - 0.02, y + 0.20, road)
        say(c, xb + 0.10, y + 0.20, block, pos="right", color="accent")
