"""L1, Chapter 8, fig:l1-08-with-without. Deaths of young Chthamalus in one year with and without Semibalanus, read from
data/L1/connell-barnacles (Connell 1961)."""

from _l1_08 import CODE, STRONG, frame, rows, slab, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
DARK = tint("ink", 0.35)
ALL = rows("connell-barnacles", "deaths")
NAMES = ["$0.7$", "$0.2$", "$0$", "", "$-0.3$"]


@figure("l1-08-with-without", size=(W, H), panels=2, aspect="auto",
        alt="Two bar charts of the percent of young Chthamalus that died in a year on five areas each. With Semibalanus the bars are 73, 90, 62, 100 and 98 percent inside cages and 89, 82, 50,"
            " 87 and 90 without cages. Without Semibalanus they are 25, 47, 28, 53 and 9, and 6, 23, 25, 59 and 35.")
def with_without(a, b):
    for c, cage, name in ((a, "yes", "with a cage against whelks"), (b, "no", "without a cage")):
        c.view(-0.7, 5.05, -22, 132)
        c.caption = name
        for k, row in enumerate(r for r in ALL if r["cage"] == cage):
            x = k + 0.52
            slab(c, x - 0.33, x, 0, float(row["with_percent"]), DARK)
            slab(c, x, x + 0.33, 0, float(row["without_percent"]), "white")
        frame(c, (0, 5), (0, 100), "height above mid-tide (m)", "died in a year (\\%)", xticks=[k + 0.52 for k in range(5)], xticklabels=NAMES, yticks=(0, 25, 50, 75, 100), over=(0.0, 0.04))
    for c in (a, b):
        c.text((3.52, 0), "\\strut pool", pos="below", gap=3.5)
    for c, fill, words in ((a, DARK, "with the neighbour"), (b, "white", "neighbour removed")):
        slab(c, 0.75, 1.0, 121, 129, fill)
        c.text((1.0, 125), "\\strut " + words, pos="right", gap=4)
