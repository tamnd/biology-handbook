"""F6, Chapter 4, fig:f6-04-copy-box (05-what-a-function-may-change.md). The function gets a copy, with and without return."""

from _f6_04 import HOT, bent, box, code, dish, say, strike, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95


@figure("f6-04-copy-box", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two panels. Panel a, nothing comes back: a dish of main with a box cells 100, and an arrow with the word copy to a second box cells in the function divide, where 100 is crossed out and 200 stands below. No arrow leads back, and "
            "main still has 100. Panel b, the result comes back: the same copy goes in and stays 100, 200 is worked out below it, and an arrow with the word return carries 200 back into the box cells of main, where 100 is crossed out.")
def copy_box(a, b):
    for c in (a, b):
        back = c is b
        c.view(0, 2.56, 0, 2.45)
        c.rounded_rect(0.02, 0.05, 1.02, 2.40, 0.07, fill=tint("ink", 0.95), color="muted", width=0.8)
        c.rounded_rect(1.62, 0.62, 2.54, 2.40, 0.07, fill=tint("ink", 0.86), color="ink", width=1.0)
        code(c, 0.52, 2.25, "main")
        code(c, 2.08, 2.25, "divide")
        dish(c, 0.52, 0.42, 0.78)
        code(c, 0.52, 1.93, "cells")
        code(c, 2.08, 1.93, "cells")
        for x, two in ((0.52, back), (2.08, not back)):
            y0 = 1.10 if two else 1.46
            box(c, x, (y0 + 1.80) / 2, 0.56, 1.80 - y0, fill=HOT if two else "white")
            code(c, x, 1.63, "100")
            if two:
                strike(c, x, 1.63, 0.34)
                code(c, x, 1.27, "200", color="accent")
        c.arrow((0.84, 1.63), (1.76, 1.63), width=1.4)
        say(c, 1.32, 1.80, "copy")
        if back:
            code(c, 2.08, 1.27, "200", color="accent")
            c.arrow((1.76, 1.27), (0.84, 1.27), color="accent", width=1.8)
            code(c, 1.32, 1.10, "return", color="accent")
    a.caption, b.caption = "nothing comes back", "the result comes back"
