"""F6, Chapter 16, fig:f6-16-three-cells. Three records by hand: two numbers of birds and an empty cell."""

from _f6_16 import GLASS, code, say, sparrow, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
X = [0.92, 2.56, 4.20]


@figure("f6-16-three-cells", size=(W, H), aspect="equal",
        alt="Three records. In the first somebody counted four sparrows, in the second the number is empty, in the third "
            "there are two. Six birds in two counted records give 3, and six birds in three records give 2.")
def three_cells(c):
    c.view(0, W, 0, H)
    for i, (x, n) in enumerate(zip(X, (4, None, 2))):
        c.rounded_rect(x - 0.76, 1.52, x + 0.76, 2.48, 0.06, fill="white" if n else GLASS, color="ink", width=1.0)
        if n:
            for j in range(n):
                dx, dy, size = (-0.27 + 0.56 * (j % 2), 0.45 * (j // 2), 0.37) if n == 4 else (-0.25 + 0.60 * j, 0.08, 0.50)
                sparrow(c, x + dx, 1.58 + dy, size, k=0.6, fine=False)
        else:
            say(c, x, 2.00, "nobody wrote it")
        c.rounded_rect(x - 0.26, 2.54, x + 0.26, 2.84, 0.04, fill="white", color="ink", width=0.9)
        if n:
            code(c, x, 2.69, str(n))
    for y, left, right, col in ((0.92, "leave the empty cell out", r"$6 \div 2 = 3$ birds", "ink"), (0.40, "count the empty cell as 0", r"$6 \div 3 = 2$ birds", "accent")):
        say(c, 0.30, y, left, pos="right", color=col)
        c.arrow((2.40, y), (3.10, y), color=col, width=1.4)
        say(c, 3.26, y, right, pos="right", color=col)
