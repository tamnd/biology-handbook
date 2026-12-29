"""B1, Chapter 15, fig:b1-15-burden (section 4). Deaths with resistant bacteria: the estimates for 2019 (Murray and others, 2022) and for 2021 (GBD 2021 study, 2024)."""

from _b1_15 import head, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.35
ROWS = [("2019", 1.27, 0.911, 1.71, 3.35), ("2021", 1.14, 1.00, 1.28, 2.75), ("2019", 4.95, 3.62, 6.57, 1.35), ("2021", 4.71, 4.23, 5.19, 0.75)]


@figure("b1-15-burden", size=(W, H), aspect="equal",
        alt="A chart with four horizontal bars of uncertainty on a scale from 0 to 7 million deaths a year. Attributable to resistance: 2019 a point at 1.27 with a bar from "
            "0.91 to 1.71, 2021 a point at 1.14 with a bar from 1.00 to 1.28. Associated with resistance: 2019 a point at 4.95 with a bar from 3.62 to 6.57, 2021 a point "
            "at 4.71 with a bar from 4.23 to 5.19.")
def burden(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 7), (0, 4), box=(0.62, 0.50, W - 0.20, 2.26))
    for x in range(8):
        c.segment(f(x, 0), f(x, 4), color="light", width=0.6)
    f.axes(x="", y="", xticks=range(0, 8), yticks=[], over=(0.10, 0.0), grid=False)
    say(c, W - 0.04, 0.12, "million deaths a year", pos="left")
    for year, x, lo, hi, y in ROWS:
        say(c, 0.56, f(0, y)[1], year, pos="left")
        c.path([f(lo, y), f(hi, y)], color="ink", width=1.6)
        for e in (lo, hi):
            p = f(e, y)
            c.path([p - (0, 0.055), p + (0, 0.055)], color="ink", width=1.6)
        c.circle(f(x, y), 0.052, fill="ink", color="white", width=0.8)
    for x0, x1, y in ((2.05, 3.75, 3.05), (2.1, 3.40, 1.05)):
        c.polygon([f(x0, y) - (0, 0.09), f(x1, y) - (0, 0.09), f(x1, y) + (0, 0.09), f(x0, y) + (0, 0.09)], fill="white", color=None)
    head(c, *f(2.10, 3.05), "attributable", pos="right")
    head(c, *f(3.35, 1.05), "associated", pos="left")
