"""F6, Chapter 12, fig:f6-12-in-place (05-the-rule-you-did-not-mean.md). A grid that is read and changed at the same time."""

from _f6_12 import BLINKER, head, say, square, step, sweep, w, world
from bhb.figlib import figure

W, H = w(1), 3.40


@figure("f6-12-in-place", size=(W, H), aspect="equal",
        alt="Upper strip: a row of three living squares becomes a column of three in a new grid. Lower strip: the"
            " same start, changed in place row by row. In row 1 two squares come alive in place of one, and the "
            "end is a lopsided shape. A frame marks the first wrong square.")
def in_place(c):
    c.view(0, W, 0, H)
    s = 0.215
    x = [0.06 + k * 1.365 for k in range(4)]
    head(c, x[0], 3.22, "a new grid", pos="right")
    world(c, x[0], 1.98, BLINKER, s)
    c.arrow((x[0] + 5 * s + 0.05, 1.98 + 2.5 * s), (x[1] - 0.05, 1.98 + 2.5 * s), width=1.3)
    world(c, x[1], 1.98, step(BLINKER), s)
    say(c, x[2], 2.66, "The machine reads the old grid", pos="right")
    say(c, x[2], 2.44, "and writes in the new one.", pos="right")
    head(c, x[0], 1.60, "the same grid", pos="right")
    names = ["start", "rows 0 and 1", "row 2", "row 3"]
    for k, upto in enumerate((0, 2, 3, 4)):
        world(c, x[k], 0.36, sweep(BLINKER, upto), s)
        say(c, x[k] + 2.5 * s, 0.18, names[k])
        if k:
            c.arrow((x[k - 1] + 5 * s + 0.05, 0.36 + 2.5 * s), (x[k] - 0.05, 0.36 + 2.5 * s), width=1.3)
    square(c, x[1] + 3 * s, 0.36 + 3 * s, s, fill=None, color="accent", width=2.2)
