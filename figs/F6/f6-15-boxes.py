"""F6, Chapter 15, fig:f6-15-boxes (01-a-language-made-for-tables.md). Places from 0 and from 1, and a whole vector at once."""

from _f6_15 import PALE, code, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.10
MASS = (3750, 3800, 3250)
MEAN = sum(MASS) // 3
assert MEAN == 3600 and [m - MEAN for m in MASS] == [150, 200, -350]
BOX, TALL = 0.66, 0.30


def row(c, x, y, words, fill="white", color="ink"):
    for i, v in enumerate(words):
        rect(c, x + BOX * i, y, x + BOX * (i + 1), y + TALL, fill=fill, color=color)
        code(c, x + BOX * (i + 0.5), y + TALL / 2, v)


@figure("f6-15-boxes", size=(W, H), aspect="equal",
        alt="Above, the same three masses, 3750, 3800 and 3250, stand twice in a row of three boxes. At the left, under Go, "
            "the places are 0, 1 and 2. At the right, under R, they are 1, 2 and 3. Below, the row 3750, 3800, 3250 minus "
            "one box with 3600 gives a row of three boxes with 150, 200 and minus 350. The box with 3600 is drawn again, "
            "pale, under each of the three masses.")
def boxes(c):
    c.view(0, W, 0, H)
    words = [str(m) for m in MASS]
    for x, name, first in ((0.30, "Go: places from 0", 0), (2.98, "R: places from 1", 1)):
        head(c, x + 1.5 * BOX, 2.96, name)
        row(c, x, 2.40, words)
        for i in range(3):
            code(c, x + BOX * (i + 0.5), 2.24, str(first + i), color="accent")
    c.segment((0.04, 1.96), (W - 0.04, 1.96), color="light", width=0.8)
    code(c, W / 2, 1.76, "masses - mean(masses)")
    x = 0.30
    row(c, x, 1.18, words)
    row(c, x, 0.70, [str(MEAN)] * 3, fill=PALE, color="muted")
    for i in range(3):
        code(c, x + BOX * (i + 0.5), 1.09, "-")
    c.arrow((x + 3 * BOX + 0.12, 1.09), (2.86, 1.09), width=1.8)
    row(c, 2.98, 0.94, ["150", "200", "-350"])
    say(c, x + 1.5 * BOX, 0.46, "one mean, used three times")
    say(c, 2.98 + 1.5 * BOX, 0.46, "three answers at once")
    say(c, W / 2, 0.14, "all numbers in g")
