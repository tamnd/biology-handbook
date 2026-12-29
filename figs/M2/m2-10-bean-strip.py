"""M2, Chapter 10, fig:m2-10-bean-strip. The shield holds, and the shield fails: four panels in the order of events."""

from _m2_10 import CELL, CELL_EDGE, FAT, RED, bean, inch, lines, red_cell, square
from bhb.figlib import BACK, figure, tint

PANELS = 4


def stock(c, x, y, squares, dots):
    """Six squares of NADPH and six dots of glutathione, of which the first `squares` and `dots` are full."""
    for k in range(6):
        i, j = k % 3, k // 3
        square(c, (x + 0.19 * (i - 1), y + 0.28 - 0.17 * j), full=k < squares, cut=True, r=0.055, word=None)
        c.circle((x + 0.19 * (i - 1), y - 0.10 - 0.17 * j), 0.052, fill=FAT if k < dots else "white", color=FAT, width=1.0)


def peroxide(c, *pts):
    for p in pts:
        c.circle(p, 0.04, fill=RED, color=RED, width=0.5)


@figure("m2-10-bean-strip", size=(5.29, 2.95),
        alt="Four panels. One, before the beans: a red cell with six full squares, NADPH, and six full dots, glutathione. Two,"
            " beans and a cell with much G6PD: a broad arrow fills the squares, and peroxide becomes water. Three, beans and"
            " a cell with little G6PD: a thin arrow, squares and dots mostly open, peroxide stays. Four: a cell with dark"
            " clumps at its edge, and a macrophage that takes it up.")
def draw(c):
    inch(c)
    y, r, xs = 1.40, 0.52, (0.56, 1.90, 3.24, 4.60)
    for k, x in enumerate(xs):
        c.label((x, 2.44), str(k + 1), pos="center")
    for x, full, dots in zip(xs, (6, 5, 1), (6, 5, 1)):
        red_cell(c, x, y, r, dent=False)
        stock(c, x, y, full, dots)
    # how fast the squares are filled
    for x, w in zip(xs, (1.0, 4.2, 1.0)):
        c.arrow((x - 0.44, 0.66), (x - 0.24, 0.90), color="protein", width=w)
        c.text((x - 0.44, 0.66), "G6PD", pos="below", gap=1, color="protein")
    # the beans and the peroxide
    for x in xs[1:3]:
        bean(c, x - 0.40, 2.16, 0.10, 20)
        bean(c, x - 0.24, 2.05, 0.10, -30)
    peroxide(c, (1.98, 2.06), (2.10, 2.12), (2.13, 1.99))
    c.spline([(2.22, 2.00), (2.48, 1.84), (2.57, 1.52)], color="muted", width=1.2, arrow="->")
    c.label((2.58, 1.40), r"\mathrm{H_2O}", pos="center")
    peroxide(c, (3.32, 2.06), (3.46, 2.12), (3.50, 1.98), (3.62, 1.88), (3.72, 1.74), (3.80, 1.58), (3.82, 1.40), (3.66, 2.04), (3.79, 1.88),
             (3.36, 2.20))
    # the end
    x = xs[3]
    c.spline([(x - 0.62, y + 0.10), (x - 0.72, y - 0.40), (x - 0.42, y - 0.86), (x + 0.20, y - 0.92), (x + 0.62, y - 0.55),
              (x + 0.62, y + 0.12), (x + 0.44, y + 0.22), (x + 0.42, y - 0.22), (x + 0.10, y - 0.44), (x - 0.24, y - 0.40),
              (x - 0.42, y - 0.12), (x - 0.46, y + 0.16)], closed=True, color="ink", width=1.0, fill=tint("series4", 0.72), layer=BACK)
    c.spline([(x - 0.30, y - 0.72), (x - 0.04, y - 0.62), (x + 0.24, y - 0.70), (x + 0.06, y - 0.82), (x - 0.18, y - 0.82)], closed=True,
             color="ink", width=0.7, fill=tint("series4", 0.35))
    body = [(-0.34, 0.12), (-0.24, 0.42), (0.02, 0.38), (0.26, 0.46), (0.36, 0.12), (0.28, -0.16), (0.0, -0.30), (-0.27, -0.20)]
    c.spline([(x + a, y + 0.10 + b) for a, b in body], closed=True, color=CELL_EDGE, width=1.2, fill=CELL)
    for a, b in ((-0.21, 0.24), (0.02, 0.27), (0.21, 0.30), (0.24, 0.02), (0.02, -0.17), (-0.19, -0.06)):
        c.circle((x + a, y + 0.10 + b), 0.05, fill="#5a1f1a", color="ink", width=0.5)
    for x, words in zip(xs, ("before|the beans", "beans and|much G6PD", "beans and|little G6PD", "taken up by a|macrophage")):
        lines(c, (x, 0.20), words)
    # the signs
    row = -0.24
    square(c, (0.10, row), cut=True, r=0.055, word="right")
    c.circle((1.10, row), 0.052, fill=FAT, color=FAT, width=1.0)
    c.text((1.16, row), "glutathione", pos="right", gap=2)
    peroxide(c, (2.28, row))
    c.text((2.32, row), "peroxide", pos="right", gap=2)
    c.circle((3.24, row), 0.05, fill="#5a1f1a", color="ink", width=0.5)
    c.text((3.29, row), "clumps of haemoglobin", pos="right", gap=2)
