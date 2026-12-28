"""L5, Chapter 3, fig:l5-03-scale-bar (03-how-large-is-it.md). A page and its copy at 70 percent. The bar is 0.4 of the fruit on both: 10 mm of 25 mm."""

from _l5_03 import CODE, bar, head, maple, page, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.45
COPY = 0.70
LONG = 1.95          # the fruit on the left page, in inches


@figure("l5-03-scale-bar", size=(W, H), aspect="equal",
        alt="Two pages with the same winged fruit of a maple. The left page is the original. Under the fruit stands a bar marked 10 mm, and the words times 3. The right page is "
            "a copy at 70 percent: the fruit and the bar are both shorter by the same share, and the words times 3 are still there, crossed out with a red line. The bar goes "
            "into the fruit two and a half times on both pages.")
def scale_bar(c):
    c.view(0, W, 0, H)
    wide, high = 2.62, 2.0
    for x0, k, name in ((0.06, 1.0, "original"), (3.28, COPY, r"copy at 70\%")):
        y1 = H - 0.33
        y0 = y1 - high * k
        x1 = x0 + wide * k
        page(c, x0, y0, x1, y1, rings=False)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        a = x0 + 0.32 * k
        maple(c, put(a, y1 - 0.55 * k, LONG * k), k * 1.1)
        yb = y1 - 1.13 * k
        for i in range(3):
            long = LONG * k * 0.4 * (1 if i < 2 else 0.5)
            bar(c, a + LONG * k * 0.4 * i, yb, long, k, color="accent" if i == 0 else "muted")
        say(c, a, yb - 0.21, "10 mm", pos="right", color="accent")
        ym = yb - 0.21 - (0.30 if k == 1 else 0.22)
        say(c, a, ym, r"$\times 3$", pos="right")
        if k < 1:
            c.segment((a + 0.02, ym - 0.03), (a + 0.25, ym + 0.03), color="accent", width=2.0)
    c.arrow((2.80, 1.25), (3.18, 1.25), color="ink", width=1.8)
