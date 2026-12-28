"""F4, Chapter 2, fig:opening-plate. Lind's scurvy trial of 1747, drawn as a plate. Twelve alike sailors shared one

place and one diet, and six pairs each took a different cure at the same time. Only the citrus pair recovered, so the
recovery belongs to the fruit.
"""

import math

from _f4_fair import box, cup, frame, person, say, w
from bhb.figlib import figure

ALT = ("A plate in the style of an old ship's log. Across the top, the hull of a ship with twelve men in a row of"
       " bunks, all in one hull to show one place and one diet. Below, six cups in a line, one for each pair of"
       " sailors, each labelled with its daily cure: cider, elixir of vitriol, vinegar, sea water, a spice paste, and"
       " two oranges and a lemon. Five of the cups are drawn plain. The sixth, the citrus cup, is drawn with fruit"
       " and framed, and an arrow from it points to two standing figures marked recovered, while the other ten"
       " figures stay in their bunks marked little change, with the cider pair a little better. A banner reads"
       " twelve alike men, one diet, six cures, side by side. The plate shows that because everything but the cure"
       " was held the same, the recovery of the citrus pair can be laid at the door of the fruit.")

SIZE = (w(1.0), 3.4)
CURES = ("cider", "vitriol", "vinegar", "sea water", "spice paste", "citrus")


def bunk(c, x, y, half=1.6):
    """A man in his bunk: a head on a pillow and a body under a blanket."""
    c.path([(x - half, y + 1.7), (x - half, y), (x + half, y), (x + half, y + 1.0)], width=1.0)
    c.path([(x - 0.35 * half, y), (x - 0.35 * half, y + 0.8), (x + 0.7 * half, y + 0.65), (x + half, y + 0.35)],
           width=0.9)
    c.circle((x - 0.64 * half, y + 0.62), 0.45, width=0.9, fill="white")


def orange(c, x, y, r=0.72):
    c.circle((x, y), r, width=0.9, fill="accent")


def lemon(c, x, y):
    ends = [math.pi * k / 16 for k in range(32)]
    c.path([(x + 1.0 * math.cos(a), y + 0.62 * math.copysign(abs(math.sin(a)) ** 1.5, math.sin(a))) for a in ends],
           width=0.9, closed=True, fill="white")


@figure("f4-02-opening-plate", size=SIZE, aspect="equal", alt=ALT)
def opening_plate(c):
    wide, high = frame(c, *SIZE)
    c.view(0, wide, 2.0, high + 2.0)
    high += 2.0
    mid = wide / 2
    box(c, 0.1, high - 2.9, wide - 0.1, high - 0.1)
    say(c, mid, high - 1.5, "twelve alike men, one diet, six cures, side by side")

    # the ship: one hull round the twelve bunks
    hull = [(0.4, 30.2), (wide - 0.4, 30.2), (wide - 1.6, 27.2), (wide - 3.6, 23.4), (3.4, 23.4), (1.4, 27.2)]
    c.path(hull, width=1.2, closed=True)
    column = [5.5 + 8.1 * k for k in range(6)]
    for x in column:
        for dx in (-1.95, 1.95):
            bunk(c, x + dx, 27.2)
    say(c, mid, 25.2, "one place, one diet, one stretch of time")

    # a cure for each pair
    for k, (x, cure) in enumerate(zip(column, CURES)):
        citrus = k == 5
        if citrus:
            orange(c, x - 0.76, 19.2)
            orange(c, x + 0.76, 19.2)
            lemon(c, x, 20.0)
        c.segment((x, 23.0), (x, 21.4 if citrus else 19.8), color="muted", width=1.0, arrow="->")
        cup(c, x, 16.4)
        say(c, x, 14.6, cure)
        c.segment((x, 13.4), (x, 10.9), color="accent" if citrus else "muted", width=1.3 if citrus else 1.0, arrow="->")
        for dx in (-1.95, 1.95):
            if citrus:
                person(c, x + 0.75 * dx, 6.0, h=4.4)
            else:
                bunk(c, x + dx, 7.6)
    box(c, column[5] - 3.5, 3.0, column[5] + 3.5, 21.2, color="accent", width=1.3)
    say(c, column[5], 4.5, "recovered")
    c.brace((column[4] + 3.4, 6.7), (column[0] - 3.4, 6.7), amplitude=5)
    say(c, (column[0] + column[4]) / 2, 4.5, "little change; the cider pair did a little better")
