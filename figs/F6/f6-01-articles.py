"""F6, Chapter 1, fig:f6-01-articles (06-hello-cell-across-scales.md). 111 dots, one for about 100 articles.

The numbers are those of Abeysooriya and co-workers (2021): 11,117 articles with gene lists in spreadsheet files, and an
error in 3,436 of them (30.9 percent). 0.309 times 111 dots makes 34 dots.
"""

from _f6_01 import say, w
from bhb.figlib import figure, tint

ALL, BAD = 11117, 3436
DOTS = round(ALL / 100)
DARK = round(DOTS * BAD / ALL)
W, H = w(0.95), 2.02
ROWS = 6


@figure("f6-01-articles", size=(W, H), aspect="equal",
        alt="A field of 111 dots in rows. Each dot stands for about 100 articles that came with a gene list in a spreadsheet file. The first 34 dots are dark and carry the label at least one gene name changed, 3,436 articles. The other "
            "77 dots are light and carry the label no such error found, 7,681 articles.")
def articles(c):
    assert (DOTS, DARK, ALL - BAD) == (111, 34, 7681)
    c.view(0, W, 0, H)
    step = 0.232
    cols = -(-DOTS // ROWS)
    x0 = (W - (cols - 1) * step) / 2
    pts = [(x0 + (i // ROWS) * step, H - 0.13 - (i % ROWS) * step) for i in range(DOTS)]
    for i, p in enumerate(pts):
        c.circle(p, 0.083, n=36, fill="accent" if i < DARK else tint("ink", 0.88), color="accent" if i < DARK else "muted", width=0.8)
    say(c, x0 - 0.08, 0.40, "at least one gene name", pos="right", color="accent")
    say(c, x0 - 0.08, 0.22, "changed: 3,436 articles", pos="right", color="accent")
    say(c, x0 + 9.0 * step, 0.40, "no such error found:", pos="right")
    say(c, x0 + 9.0 * step, 0.22, "7,681 articles", pos="right")
