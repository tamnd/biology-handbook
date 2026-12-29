"""F6, Chapter 4, fig:f6-04-opening-plate (index.md). One wrong step of one program, used for five sets of data."""

from _f6_04 import coil, head, say, sheet, step, w
from bhb.figlib import figure

W, H = w(1), 3.55
ROWS = [3.32, 2.87, 2.42, 1.97, 1.52]


@figure("f6-04-opening-plate", size=(W, H), aspect="equal",
        alt="Five sheets of data stand on the left. All five lead into one box in the middle, which is one step of a program. In the box a plus sign turns into a minus sign. Five coiled shapes come out on the right, and all five coil the "
            "wrong way round. Below stand one coil and its mirror image, side by side with a mirror between them.")
def plate(c):
    c.view(0, W, 0, H)
    mid = ROWS[2]
    x0, x1 = 1.98, 3.16
    for i, y in enumerate(ROWS):
        sheet(c, 0.12, y - 0.17, 0.50, 0.34, seed=i)
        a, b = mid + 0.30 * (y - mid), mid + 0.30 * (y - mid)
        c.arrow((0.74, y), (x0 - 0.05, a), width=1.1)
        c.arrow((x1 + 0.05, b), (4.02, y), width=1.1)
        coil(c, 4.70, y, [1.00, 0.82, 1.06, 0.90, 0.72][i], [0.115, 0.14, 0.10, 0.125, 0.14][i], [5.25, 3.25, 6.25, 4.25, 3.25][i], angle=-90, right=False, color="accent", k=0.75)
    step(c, (x0 + x1) / 2, mid, x1 - x0, 0.72)
    for cx, minus in ((2.30, False), (2.84, True)):
        c.circle((cx, mid), 0.17, fill="white", color="accent" if minus else "ink", width=1.1)
        c.segment((cx - 0.09, mid), (cx + 0.09, mid), color="accent" if minus else "ink", width=2.0)
        if not minus:
            c.segment((cx, mid - 0.09), (cx, mid + 0.09), width=2.0)
    c.arrow((2.49, mid), (2.65, mid), width=1.1)
    head(c, (x0 + x1) / 2, mid + 0.50, "one step")
    # the mirror
    m = W / 2
    c.segment((0.10, 1.20), (W - 0.10, 1.20), color="light", width=0.6)
    coil(c, m - 0.62, 0.55, 0.94, 0.17, 3.25, right=True, color="ink")
    coil(c, m + 0.62, 0.55, 0.94, 0.17, 3.25, right=False, color="accent")
    c.segment((m, 0.05), (m, 1.07), color="water", width=2.2)
    say(c, m - 0.96, 0.55, "the true turn", pos="left")
    say(c, m + 0.96, 0.55, "what came out", pos="right", color="accent")
