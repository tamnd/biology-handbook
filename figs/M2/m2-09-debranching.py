"""M2, Chapter 9, fig:m2-09-debranching. A branch of four units is cleared: three move, one is cut off."""

from _m2_09 import BACK, HOT, Part, clockwise, enzyme, hexagon, inch, tint
from bhb.figlib import figure

PANELS = 4
R, D, U = 0.05, 0.1, 0.0866  # half width of a unit, step along the main chain, step up the branch
Y, B = 0.30, 2  # height of the main chain, index of the branch point
HOTTER, GREY = tint(HOT, 0.45), tint("ink", 0.72)


def unit(k):
    return (k * D, Y)


def side(n):
    return (B * D, Y + n * U)


def main(c, n):
    for k in range(n):
        hexagon(c, unit(k), R, width=0.6)


@figure("m2-09-debranching", size=(5.29, 1.75), panels=PANELS, share=True, ratios=(1, 1, 1, 1),
        alt="Four panels with a chain of hexagons and a branch. One: the branch and the chain beyond it have four units"
            " each. Two: three orange units move to the end of the chain. Three: the last unit of the branch leaves."
            " Four: a straight chain with seven units beyond the old branch point and an enzyme at its end.")
def draw(one, two, three, four):
    for c in (one, two, three, four):
        inch(c)
        for p in ((-0.05, 0.16), (1.18, 1.10)):
            c.circle(p, 0.001, color="white", width=0.1, layer=BACK)
    strips = (one, two, three, four)
    one, two, three, four = (Part(c, (dx, 0.0)) for c, dx in zip(strips, (0.10, 0.12, 0.12, 0.0), strict=True))
    main(one, 7)
    for n in range(1, 5):
        hexagon(one, side(n), R, width=0.6, fill=GREY if n == 1 else HOTTER)
    enzyme(one, (unit(6)[0] + 0.12, Y), 0.27, 0.24)
    enzyme(one, (B * D, Y + 4 * U + 0.12), 0.27, 0.24, turn=90)

    main(two, 7)
    hexagon(two, side(1), R, width=0.6, fill=GREY)
    for n in range(2, 5):
        hexagon(two, side(n), R, width=0.6, fill="white", color="muted")
    for k in range(7, 10):
        hexagon(two, unit(k), R, width=0.6, fill=HOTTER)
    clockwise(two, (0.55, Y + 0.14), 0.27, 0.40, 160, 12, color="muted", width=1.1, arrow="->")

    main(three, 7)
    for k in range(7, 10):
        hexagon(three, unit(k), R, width=0.6, fill=HOTTER)
    x, y = side(1)
    three.path([(x + 0.02, y - 0.01), (x + 0.20, y + 0.30)], color="muted", width=1.1, arrow="->")
    hexagon(three, (x + 0.26, y + 0.40), R, width=0.6, fill=GREY)
    three.text((x + 0.34, y + 0.40), "glucose", pos="right", gap=0)

    main(four, 7)
    for k in range(7, 10):
        hexagon(four, unit(k), R, width=0.6, fill=HOTTER)
    enzyme(four, (unit(9)[0] + 0.12, Y), 0.27, 0.24)
    hexagon(four, side(1), R, width=0.6, fill="white", color="muted")
    four.path([(unit(3)[0], Y + 0.12), (unit(9)[0], Y + 0.12)], color="muted", width=0.9)
    four.label((unit(6)[0], Y + 0.13), "7", pos="above")
    for c, word in zip(strips, ("stop", "move", "cut", "go on"), strict=True):
        c.caption = word
