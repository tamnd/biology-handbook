"""F6, Chapter 16, fig:f6-16-sparrow-months. The records of 2023 by month, as the program draws them."""

from collections import Counter

from _f6_16 import dates, say, sparrow, w
from bhb.figlib import figure, tint

W, H = w(1), 3.0
NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
STEP, LOW, HIGH = 0.432, 0.38, 2.10


@figure("f6-16-sparrow-months", size=(W, H), aspect="equal",
        alt="Twelve bars for the records of tree sparrows in Viet Nam in 2023. March has the most, with 217 records, and "
            "September the fewest, with 16. A tree sparrow stands on the bar of August.")
def sparrow_months(c):
    c.view(0, W, 0, H)
    n = Counter(d[5:7] for d in dates())
    for i, name in enumerate(NAMES):
        v = n[f"{i + 1:02d}"]
        x, tall = 0.09 + STEP * i, HIGH * v / 217
        c.polygon([(x, LOW), (x + 0.33, LOW), (x + 0.33, LOW + tall), (x, LOW + tall)], fill=tint("series1", 0.35), color="series1", width=0.7)
        if i != 7:
            say(c, x + 0.165, LOW + tall + 0.12, str(v))
        else:
            say(c, x + 0.165, LOW + tall / 2, str(v))
        say(c, x + 0.165, LOW - 0.16, name)
    c.segment((0.03, LOW), (W - 0.03, LOW), color="ink", width=1.0)
    sparrow(c, 0.09 + STEP * 7 + 0.27, LOW + HIGH * 44 / 217, 0.66, mirror=True)
    say(c, W - 0.04, 2.84, "records of tree sparrows", pos="left")
