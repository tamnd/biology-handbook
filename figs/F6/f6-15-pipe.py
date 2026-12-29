"""F6, Chapter 15, fig:f6-15-pipe (02-a-data-frame-and-a-pipe.md). Seven rows go through a pipe. Real rows of the table."""

from _f6_15 import KINDS, PALE, birds, code, mark, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.25
ROWS = (("Adelie", 3750), ("Adelie", 3250), ("Adelie", None), ("Chinstrap", 3500), ("Chinstrap", 3900), ("Gentoo", 4500), ("Gentoo", 5700))
MEAN = {k: sum(m for n, m in ROWS if n == k and m) / sum(1 for n, m in ROWS if n == k and m) for k in KINDS}
assert MEAN == {"Adelie": 3500, "Chinstrap": 3700, "Gentoo": 5100}
_B = [(b[0], b[2]) for b in birds()]
assert all((k, m) in _B for k, m in ROWS if m)
X = (0.06, 1.46, 2.86, 4.30)
WIDE, TALL = 0.92, 0.245


def line(c, x, y, kind, words, fill="white"):
    rect(c, x, y, x + WIDE, y + TALL, fill=fill, width=0.8)
    c.segment((x + 0.32, y), (x + 0.32, y + TALL), color="ink", width=0.6)
    mark(c, x + 0.16, y + TALL / 2, kind, 0.062, width=0.9)
    code(c, x + 0.32 + (WIDE - 0.32) / 2, y + TALL / 2, words)


@figure("f6-15-pipe", size=(W, H), aspect="equal",
        alt="Four stages from left to right with arrows between them. The first table has seven rows, each with the sign of a "
            "species and a mass: 3750, 3250 and NA for the circle, 3500 and 3900 for the square, 4500 and 5700 for the "
            "triangle. After filter the row with NA is gone and six rows remain. After group_by the six rows stand in three "
            "separate packets of two. After summarise three rows remain with the means 3500, 3700 and 5100.")
def pipe(c):
    c.view(0, W, 0, H)
    top = 2.46
    for i, (x, name) in enumerate(zip(X, ("birds", "filter", r"group\_by", "summarise"), strict=True)):
        code(c, x + WIDE / 2, 3.08, name)
        if i:
            c.arrow((X[i - 1] + WIDE + 0.07, 1.62), (x - 0.07, 1.62), width=1.6)
    for i, (kind, m) in enumerate(ROWS):
        line(c, X[0], top - TALL * i, kind, str(m) if m else "NA", fill="white" if m else PALE)
    kept = [r for r in ROWS if r[1]]
    for i, (kind, m) in enumerate(kept):
        line(c, X[1], top - 0.12 - TALL * i, kind, str(m))
    for i, (kind, m) in enumerate(kept):
        line(c, X[2], top + 0.06 - TALL * i - 0.20 * (i // 2), kind, str(m))
    for i, kind in enumerate(KINDS):
        line(c, X[3], top + 0.06 - TALL / 2 - (2 * TALL + 0.20) * i, kind, f"{MEAN[kind]:.0f}")
    for x, words in zip(X, ("7 rows", "6 rows", "3 groups", "3 rows"), strict=True):
        say(c, x + WIDE / 2, 0.52, words)
    say(c, W / 2, 0.16, "mass in g")
