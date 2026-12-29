"""L1, Chapter 11, fig:l1-11-rice-season (02-who-feeds-the-spiders.md). Radermacher and others (2020): means of a sample in
weeks 2, 4 and 6, and the shares of the food of all spiders together. Fields among gardens and woods; the spiders are the
mean of four fields. Worked out from shares in the text: midges in week 4 (about half of 1077) and week 6 (15 percent),
hoppers in week 6 (20 to 25 percent fewer than 243), spiders in week 6 (about half of 109)."""

import numpy as np

from _l1_11 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.95
WEEKS = (2, 4, 6)
MIDGES = (1077, 0.5 * 1077, 0.15 * 1077)
HOPPERS = (12, 243, 0.775 * 243)
SPIDERS = (30, 109, 0.5 * 109)
SHARE = (63, 62, 58)


@figure("l1-11-rice-season", size=(W, H), panels=2, aspect="auto",
        alt="Two graphs for weeks 2, 4 and 6 after planting. Panel a, animals in a sample on an axis in powers of ten: gnats and midges fall from 1077 to about 540 and 160, hoppers go"
            " from 12 to 243 and about 190, spiders from 30 to 109 and about 55. Panel b, shares of the food of the spiders: gnats and midges 63, 62 and 58 percent, hoppers 37, 38 and 42"
            " percent.")
def rice_season(a, b):
    a.view(0.4, 7.0, 0.55, 3.75)
    a.caption = "animals in one sample"
    frame(a, (1.4, 6.4), (1, 3.3), "weeks after planting", "", xticks=WEEKS, yticks=(1, 2, 3), yticklabels=("10", "100", ""), over=(0.05, 0.06))
    a.text((1.4, 3), "1,000", pos="left", size="footnotesize", gap=2.6, math=False)
    for data, colour, dash, mark in ((MIDGES, "series1", "solid", "dot"), (HOPPERS, "series2", "dashed", "square"), (SPIDERS, "series3", "dotted", "triangle")):
        y = np.log10(data)
        a.path(list(zip(WEEKS, y, strict=True)), color=colour, width=1.3, dash=dash)
        for u, v in zip(WEEKS, y, strict=True):
            if mark == "dot":
                a.point((u, v), r=2.2, color=colour)
            else:
                p, q = 0.075, 0.038
                pts = [(-p, -q), (p, -q), (p, q), (-p, q)] if mark == "square" else [(-1.3 * p, -q), (1.3 * p, -q), (0, 1.6 * q)]
                a.polygon([(u + i, v + j) for i, j in pts], fill=colour, color=colour, width=0.6)
    a.text((3.35, 3.12), "\\strut gnats and midges", color="series1")
    a.text((2.62, 1.30), "\\strut hoppers", pos="right", gap=2, color="series2")
    a.text((5.25, 1.62), "\\strut spiders", color="series3")
    b.view(0.1, 7.0, -30, 126)
    b.caption = "food of the spiders"
    frame(b, (1.0, 6.9), (0, 100), "weeks after planting", "percent", xticks=WEEKS, yticks=(0, 50, 100), over=(0.02, 0.05))
    for u, m in zip(WEEKS, SHARE, strict=True):
        b.polygon([(u - 0.72, 0), (u + 0.72, 0), (u + 0.72, m), (u - 0.72, m)], fill=tint("series1", 0.72), color="series1", width=0.8)
        b.polygon([(u - 0.72, m), (u + 0.72, m), (u + 0.72, 100), (u - 0.72, 100)], fill=tint("series2", 0.72), color="series2", width=0.8)
        b.text((u, m - 11), f"\\strut {m}")
        b.text((u, 100 - 11), f"\\strut {100 - m}")
        if u == 2:
            b.text((u, 22), "\\strut midges", color="series1")
            b.text((u, 72.5), "\\strut hoppers", color="series2")
