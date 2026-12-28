"""L5, Chapter 4, fig:l5-04-long-series (02-a-year-of-dates.md). The day of full flowering of the cherry in Kyoto, 812 to 2026,
838 years (refs owidkyoto, aono2010), with the mean of the last 30 years wherever at least ten of them have a date."""

import numpy as np

from _l5_04 import w
from _l5_04_kyoto import DAYS
from bhb.figlib import figure, tint


@figure("l5-04-long-series", size=(w(1), 2.75), aspect="auto",
        alt="A cloud of grey points for the day of full flowering of the cherry in Kyoto from the year 812 to 2026, between"
            " day 84 and day 124. A red line shows the mean of thirty years. It moves up and down between days 100 and 110"
            " for a thousand years and falls after 1900 to day 94. Two labels mark day 105, which is 15 April, and day 94,"
            " which is 4 April.")
def series(c):
    assert len(DAYS) == 838 and min(DAYS.values()) == 84 and max(DAYS.values()) == 124
    c.view(690, 2230, 75.5, 128)
    c.axes(800, 2030, 80, 126, "", "", xticks=[800, 1000, 1200, 1400, 1600, 1800, 2000], yticks=[90, 100, 110, 120], origin=(800, 80), over=0.0)
    for y, d in DAYS.items():
        c.point((y, d), r=0.75, color=tint("ink", 0.55))
    runs, run = [], []
    for y in range(841, 2027):
        v = [DAYS[k] for k in range(y - 29, y + 1) if k in DAYS]
        if len(v) >= 10:
            run.append((y, float(np.mean(v))))
        elif run:
            runs.append(run)
            run = []
    runs.append(run)
    assert abs(runs[-1][-1][1] - 94.2) < 0.1
    for r in runs:
        if len(r) > 12:
            c.path(r[:-1:4] + r[-1:], color="accent", width=1.5)
    c.text((2045, 105), r"\strut 15 April", pos="right")
    c.text((2045, 94.2), r"\strut 4 April", pos="right", color="accent")
    c.segment((800, 105), (2036, 105), color="ink", width=0.7, dash="dashed")
    c.text((820, 125.5), r"\strut day of the year", pos="right", color="mutedtext")
