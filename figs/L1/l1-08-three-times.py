"""L1, Chapter 8, fig:l1-08-three-times. Three speeds of change, an example with made-up numbers: in one season the ratio
of A to B grows by the factor 1.05 a day, in the other it shrinks by 1.04 a day."""

import numpy as np

from _l1_08 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
GONE = 1e-3


def run(season, days=400):
    """The share of A in percent on each day, and the day on which B is gone (or None)."""
    ratio, share, end = 1.0, [50.0], None
    for d in range(days):
        ratio *= 1.05 if (d // season) % 2 == 0 else 1 / 1.04
        if end is None and 1 / (1 + ratio) < GONE:
            end = d + 1
        share.append(100.0 if end else 100 * ratio / (1 + ratio))
    return np.array(share), end


@figure("l1-08-three-times", size=(W, H), panels=3, aspect="auto",
        alt="Three graphs of the share of species A over 400 days from 50 percent. Seasons of 200 days: B is gone on day 142. Seasons of 40 days: the share swings between about 60 and 97"
            " percent. Seasons of 4 days: it rises slowly to about 87 percent.")
def three_times(*cs):
    for c, season in zip(cs, (200, 40, 4), strict=True):
        c.view(-85, 430, -28, 122)
        c.caption = f"seasons of {season} days"
        share, end = run(season)
        n = (end or 400) + 1
        c.path(np.stack([np.arange(n), share[:n]], axis=1), color="accent", width=1.4)
        c.segment((0, 50), (400, 50), color="muted", width=0.6, dash="dotted")
        if end:
            assert end == 142
            c.point((end, 100), r=2.4, color="ink")
            c.text((end + 8, 88), "\\strut B gone,", pos="right", gap=2)
            c.text((end + 8, 74), "\\strut day 142", pos="right", gap=2)
        frame(c, (0, 400), (0, 100), "days", "share of A (\\%)", xticks=(0, 200, 400), yticks=(0, 50, 100), over=(0.05, 0.06))
