"""A2, Chapter 5, fig:a2-05-training-spread (section 6). How much people gained from the same training, from Petrella and others and from Hubal and others."""

from _a2_05 import SHADE, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
STACKS = ((17, 0), (32, 28), (17, 58))      # people and mean growth of their fibres in percent
SIZE, LOAD = (-2, 59), (0, 250)
ALT = ("Two parts. Part a: 66 dots, one for each person, stand in three stacks. The left stack has 17 dots and a mean growth of 0 percent, the middle one 32 "
       "dots and 28 percent, the right one 17 dots and 58 percent. Part b: two horizontal bars for 585 people. The upper bar, size of the biceps, runs from "
       "minus 2 to plus 59 percent. The lower bar, largest weight, runs from 0 to plus 250 percent.")


@figure("a2-05-training-spread", size=(W, H), aspect="equal", alt=ALT)
def spread(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.13, "(a)~growth of the fibres in 66 people", pos="right")
    d, y0 = 0.155, 0.62
    for (n, mean), x, tone in zip(STACKS, (0.55, 1.28, 2.01), (tint("accent", 0.85), tint("accent", 0.50), tint("accent", 0.10)), strict=True):
        for i in range(n):
            col, row_ = i % 4, i // 4
            c.circle((x + (col - 1.5) * d, y0 + 0.08 + row_ * d), 0.062, fill=tone, color="ink", width=0.4)
        c.segment((x - 0.33, y0 - 0.02), (x + 0.33, y0 - 0.02), color="ink", width=1.0)
        say(c, x, y0 - 0.18, rf"{mean}\,\%")
        say(c, x, y0 + 0.08 + ((n - 1) // 4) * d + 0.20, f"{n}")
    say(c, 1.28, 0.16, "mean growth")
    # part b
    bx, k = 2.92, (W - 0.30 - 2.92) / 260
    x = lambda v: bx + (v + 5) * k      # noqa: E731
    say(c, 2.72, H - 0.13, "(b)~585 people, 12 weeks", pos="right")
    for v in (0, 100, 200):
        c.segment((x(v), 0.60), (x(v), 0.54), color="ink", width=0.8)
        say(c, x(v), 0.44, rf"{v}\,\%")
    c.segment((x(-5), 0.60), (x(255), 0.60), color="ink", width=1.0)
    for (a, b), y, words in ((SIZE, 1.72, "size of the biceps"), (LOAD, 1.02, "largest weight")):
        c.rounded_rect(x(a), y - 0.13, x(b), y + 0.13, 0.03, fill=SHADE, color="ink", width=0.9)
        say(c, x(0) + 0.05, y + 0.29, words, pos="right")
    say(c, x(59) + 0.06, 1.72, r"$-2$ to $59\,\%$", pos="right")
    say(c, x(125), 1.02, r"$0$ to $250\,\%$")
    say(c, x(125), 0.16, "gain")
