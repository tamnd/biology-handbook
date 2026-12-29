"""F6, Chapter 14, fig:f6-14-column (section 3). One line of the program works on each box of the row."""

from _f6_14 import HOLE, STONE, code, row, say, w
from bhb.figlib import figure

W, H = w(0.86), 3.30
BAG = [3900, 3950, 3400]
MASS = [v - 150 for v in BAG]
WIDE, HIGH, LEFT = 0.72, 0.32, 1.98


@figure("f6-14-column", size=(W, H), aspect="equal",
        alt="Four rows of boxes, one under another. with bag holds 3900, 3950, 3400. Minus 150 in each box gives mass: "
            "3750, 3800, 3250. The question mass larger than 3500 gives True, True, False. The last row keeps the "
            "two boxes 3750 and 3800.")
def column(c):
    c.view(0, W, 0, H)
    assert MASS == [3750, 3800, 3250]
    mask = [v > 3500 for v in MASS]
    lines = [("with_bag", [str(v) for v in BAG], None), ("mass", [str(v) for v in MASS], None),
             ("mass > 3500", [str(v) for v in mask], [HOLE if v else STONE for v in mask]), ("mass[mass > 3500]", [str(v) for v, ok in zip(MASS, mask) if ok], None)]
    steps = ["- 150", "> 3500", ""]
    for i, (name, values, fills) in enumerate(lines):
        y = 2.86 - 0.84 * i
        code(c, LEFT - 0.12, y + HIGH / 2, name, pos="left")
        row(c, LEFT, y, WIDE, HIGH, values, fills=fills)
        if i < 3:
            for j in range(3):
                x = LEFT + (j + 0.5) * WIDE
                if i == 2 and not mask[j]:
                    say(c, x, y - 0.26, "left out", color="muted")
                    continue
                c.arrow((x, y - 0.06), (x, y - 0.46), width=1.1)
                if steps[i]:
                    code(c, x + 0.05, y - 0.26, steps[i], pos="right")
