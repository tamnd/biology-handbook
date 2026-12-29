"""F6, Chapter 1, fig:f6-01-opening-plate (index.md). A yeast cell with its septin ring; a table before and after."""

from _f6_01 import SHADE, head, lead, say, w, yeast
from bhb.figlib import figure

W, H = w(1), 3.32
BEFORE = ["SEPT1", "TP53", "MARCH1", "ACTB"]
AFTER = ["1-Sep", "TP53", "1-Mar", "ACTB"]


def table(c, x, title, rows, marked):
    wide, tall, top = 1.42, 0.265, 1.16
    head(c, x + wide / 2, top + 0.15, title)
    for i, words in enumerate(rows):
        y = top - (i + 1) * tall
        c.polygon([(x, y), (x + wide, y), (x + wide, y + tall), (x, y + tall)], fill=SHADE if i in marked else "white", color="ink", width=0.8)
        say(c, x + wide / 2, y + tall / 2, words)


@figure("f6-01-opening-plate", size=(W, H), aspect="equal",
        alt="Two drawings of one small table side by side, with a budding yeast cell above. The yeast cell is a large round mother with a nucleus and a smaller bud on top, and a dark ring marks the narrow neck between them. The left "
            "table has the heading before and holds four gene names, SEPT1, TP53, MARCH1 and ACTB. An arrow with the words opened and saved leads to the right table, which has the heading after. It holds 1-Sep, TP53, 1-Mar and "
            "ACTB. The boxes with 1-Sep and 1-Mar stand on a tint.")
def plate(c):
    c.view(0, W, 0, H)
    m = W / 2
    q = yeast(c, m, 2.10, 1.16, k=1.1)
    lead(c, (3.58, 3.14), q([(0.20, 0.80)])[0])
    say(c, 3.60, 3.14, "bud", pos="right")
    lead(c, (3.58, 2.66), q([(0.17, 0.455)])[0])
    say(c, 3.60, 2.66, "a ring of septins", pos="right", color="accent")
    lead(c, (1.72, 2.52), q([(-0.08, 0.14)])[0])
    say(c, 1.70, 2.52, "nucleus", pos="left")
    lead(c, (3.58, 2.02), q([(0.38, -0.08)])[0])
    say(c, 3.60, 2.02, "mother cell", pos="right")
    table(c, 0.22, "before", BEFORE, ())
    table(c, W - 0.22 - 1.42, "after", AFTER, (0, 2))
    c.arrow((1.84, 0.63), (W - 1.84, 0.63), color="ink", width=1.4)
    say(c, m, 0.80, "opened and saved")
