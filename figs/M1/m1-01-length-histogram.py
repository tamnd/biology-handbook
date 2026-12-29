"""M1, Chapter 1, fig:m1-01-length-histogram (section 3). The lengths of the human proteins and of those of E. coli, from data/M1/proteins-in-numbers."""

from _m1_01 import rows, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.5
SETS = [("human", 415, 4000, 1000), ("ecoli", 271, 1200, 300)]


@figure("m1-01-length-histogram", size=(W, H), aspect="auto", panels=2, cols=1,
        alt="Two bar charts, one above the other, with the same horizontal axis: the number of residues in the chain from 0 to 2000 in steps of 100. Upper chart, human, 20,414 "
            "proteins: the bars rise to a peak of 3354 at 300 to 399 residues and fall slowly, with a tail beyond 2000. A line marks the median at 415. Lower chart, E. coli, "
            "4403 proteins: the peak of 975 is at 200 to 299, few chains pass 1000, and the median is 271.")
def histogram(a, b):
    table = [r for r in rows("proteins-in-numbers", "length-classes.csv") if int(r["from"]) < 2000]
    for c, (key, median, top, step) in zip((a, b), SETS, strict=True):
        c.view(-270, 2150, -0.44 * top, 1.30 * top)
        c.axes(0, 2000, 0, top, xlabel="", ylabel="", xticks=range(0, 2001, 500), yticks=range(0, top + 1, step),
               yticklabels=[str(v) for v in range(0, top + 1, step)], over=0)
        for r in table:
            x, n = int(r["from"]), int(r[key])
            c.polygon([(x + 6, 0), (x + 94, 0), (x + 94, n), (x + 6, n)], fill=tint("protein", 0.45), color=None)
        c.path([(median, 0), (median, 0.98 * top)], color="ink", width=1.4)
        say(c, median + 25, 0.94 * top, f"median {median}", pos="right")
        say(c, -265, 1.19 * top, "proteins", pos="right")
        say(c, 1000, -0.36 * top, "residues in the chain")
    a.caption = "human, 20,414 proteins"
    b.caption = r"\textit{E. coli}, 4,403 proteins"
