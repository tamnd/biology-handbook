"""M1, Chapter 15, fig:m1-15-phosphate-cycle. A kinase puts a phosphate on, two arginines hold it, a phosphatase takes it
off."""

from _m1_15 import ENZ, PRO, inch, lines, phosphate, sign
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

PANELS = 4


def enzyme(c, held):
    """The enzyme that is switched, with its tail loose or lying on the body. Gives the end of the tail."""
    c.spline([(-0.5, -0.05), (-0.42, 0.24), (-0.1, 0.30), (0.24, 0.27), (0.48, 0.08), (0.42, -0.24), (0.0, -0.36),
              (-0.40, -0.30)], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, 0.6), layer=FILL)
    if held:
        way = [(-0.36, 0.16), (-0.44, 0.38), (-0.24, 0.40), (-0.12, 0.18), (0.02, 0.0)]
    else:
        way = [(-0.36, 0.16), (-0.44, 0.38), (-0.30, 0.50), (-0.12, 0.44), (0.04, 0.56)]
    c.spline(way, color="white", width=4.4, cap="round", layer=MAIN)
    c.spline(way, color=ENZ, width=2.4, cap="round", layer=MAIN)
    return way[-1]


def helper(c, at, color):
    x, y = at
    pts = [(-0.34, 0.02), (-0.26, 0.24), (0.04, 0.28), (0.30, 0.18), (0.34, -0.04), (0.20, -0.17), (0.08, -0.10),
           (-0.04, -0.09), (-0.16, -0.18), (-0.30, -0.14)]
    c.spline([(x + p, y + q) for p, q in pts], closed=True, color=color, width=0.9, fill=tint(color, 0.65), layer=BACK)


def frame(c):
    inch(c)
    for p in ((-0.58, -0.42), (0.58, 1.62)):
        c.circle(p, 0.001, color="white", width=0.1, layer=BACK)


@figure("m1-15-phosphate-cycle", size=(5.29, 2.75), panels=PANELS, share=True, ratios=(1, 1, 1, 1),
        alt="Four panels. One: a kinase, drawn as an orange shape, holds ATP with three discs marked P, and beside it a"
            " plum enzyme with a loose tail that ends in OH. Two: the last disc P sits on the tail, and ADP with two"
            " discs leaves. Three: the tail lies on the plum enzyme, and the disc P is held between two plus signs."
            " Four: a second enzyme brings water, the disc P leaves, and the tail is loose again.")
def draw(one, two, three, four):
    for c in (one, two, three, four):
        frame(c)
    x, y = enzyme(one, False)
    one.text((x + 0.02, y), "OH", pos="right", gap=0.02)
    helper(one, (0.0, 1.12), PRO)
    lines(one, (0.0, 1.46), "kinase", pos="above", gap=0)
    for i in range(3):
        phosphate(one, (-0.18 + 0.19 * i, 0.93))
    lines(one, (-0.29, 0.90), "ATP", pos="left", gap=0)
    x, y = enzyme(two, False)
    phosphate(two, (x + 0.08, y + 0.05))
    for i in range(2):
        phosphate(two, (-0.26 + 0.19 * i, 1.12))
    lines(two, (0.06, 1.12), "ADP", pos="right", gap=0)
    two.arrow((-0.17, 1.28), (-0.17, 1.58), color="muted", width=0.9)
    x, y = enzyme(three, True)
    phosphate(three, (x + 0.06, y - 0.04))
    sign(three, (0.25, 0.09), "+")
    sign(three, (0.21, -0.18), "+")
    x, y = enzyme(four, False)
    four.text((x + 0.02, y), "OH", pos="right", gap=0.02)
    helper(four, (0.0, 1.12), "series3")
    lines(four, (0.0, 1.46), "phosphatase", pos="above", gap=0)
    phosphate(four, (-0.32, 0.72))
    four.arrow((-0.42, 0.72), (-0.60, 0.72), color="muted", width=0.9, layer=MARK)
    lines(four, (0.12, 0.76), "water", pos="right", gap=0)
    for c, word in ((one, "ready"), (two, "phosphate on"), (three, "held: on"), (four, "taken off")):
        c.caption = word
