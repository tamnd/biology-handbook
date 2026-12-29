"""F6, Chapter 10, fig:f6-10-bean-three-ways (03-axes-by-program.md). Four measurements of a bean plant, drawn three times."""

from _f6_10 import code, rect, say, seedling, w
from bhb.figlib import figure

W, H = w(1), 2.45
DAYS, HIGH = [2, 4, 6, 8], [5, 30, 90, 150]


@figure("f6-10-bean-three-ways", size=(W, H), aspect="equal",
        alt="Three panels with the same four measurements of a bean plant. Panel a, runs and is wrong: four dots go down "
            "from the upper left to the lower right, and no axis is drawn. Panel b, right way up: four dots go up from the "
            "lower left to the upper right, still without axes. Panel c, with axes: the same rising dots with an axis "
            "time, days from 0 to 8 and an axis height, mm from 0 to 150, and a small bean plant beside the last dot.")
def bean_three_ways(c):
    c.view(0, W, 0, H)
    y0, y1 = 0.46, 1.98

    def dots(x, y):
        for d, h in zip(DAYS, HIGH):
            c.circle((x(d), y(h)), 0.048, n=30, fill="series1", color="ink", width=0.5)

    for x0, words, up in ((0.03, "(a)~runs and is wrong", False), (1.46, "(b)~right way up", True)):
        rect(c, x0, y0, x0 + 1.31, y1, width=0.8)
        dots(lambda d: x0 + 0.12 + d / 8 * 1.07, lambda h: (y0 + 0.14 + h / 160 * 1.30) if up else (y1 - 0.14 - h / 160 * 1.30))
        say(c, x0 + 0.66, 2.25, words)
    # (c): the axes, the numbers at the ticks and the words
    a, b, top = 3.30, 4.36, y0 + 1.36
    say(c, 4.10, 2.25, "(c)~with axes")

    def px(d):
        return a + d / 8 * (b - a)

    def py(h):
        return y0 + h / 150 * (top - y0)
    seedling(c, 4.90, y0, top - y0, pot=0.28, k=0.9)  # as high as the last dot
    c.segment((a, y0), (b + 0.08, y0), color="ink", width=1.0)
    c.segment((a, y0), (a, top + 0.06), color="ink", width=1.0)
    for d in (0, 2, 4, 6, 8):
        c.segment((px(d), y0), (px(d), y0 - 0.05), color="ink", width=0.9)
        code(c, px(d), y0 - 0.14, str(d))
    for h in (0, 50, 100, 150):
        c.segment((a, py(h)), (a - 0.05, py(h)), color="ink", width=0.9)
        code(c, a - 0.07, py(h), str(h), pos="left")
    say(c, (a + b) / 2, 0.10, "time, days")
    say(c, a - 0.36, top + 0.18, "height, mm", pos="right")
    dots(px, py)
