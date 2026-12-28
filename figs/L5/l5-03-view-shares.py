"""L5, Chapter 3, fig:l5-03-view-shares (04-views-that-decide.md). Rzanny et al. 2019: the first name was right, in percent, for five single views and three sets."""

from _l5_03 import CODE, PALE, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.72
ROWS = [("entire plant", 77.4), ("leaf from above", 81.1), ("leaf from below", 81.8), ("flower, front", 87.1), ("flower, side", 88.2), None,
        ("flower side, leaf", 93.7), ("flower front, side, leaf", 95.8), ("all five views", 97.1)]


@figure("l5-03-view-shares", size=(W, H), aspect="equal",
        alt="Eight horizontal bars for the share of right names. One picture: entire plant 77.4, leaf from above 81.1, leaf from below 81.8, flower from the front 87.1, flower "
            "from the side 88.2. More pictures: flower side and leaf 93.7, flower front, flower side and leaf 95.8, all five 97.1. The axis goes from 0 to 100 percent.")
def view_shares(c):
    c.view(0, W, 0, H)
    x0, wide = 1.84, 2.95
    y = H - 0.14
    for row in ROWS:
        if row is None:
            y -= 0.12
            continue
        name, v = row
        many = v > 90
        c.polygon([(x0, y - 0.09), (x0 + wide, y - 0.09), (x0 + wide, y + 0.09), (x0, y + 0.09)], fill=tint("muted", 0.90), color=None)
        c.polygon([(x0, y - 0.09), (x0 + wide * v / 100, y - 0.09), (x0 + wide * v / 100, y + 0.09), (x0, y + 0.09)], fill="accent" if many else tint("ink", 0.45), color=None)
        say(c, x0 - 0.06, y, name, pos="left")
        say(c, x0 + wide + 0.08, y, f"{v}", pos="right")
        y -= 0.272
    c.segment((x0, 0.33), (x0 + wide, 0.33), color="ink", width=0.9)
    for t in (0, 25, 50, 75, 100):
        x = x0 + wide * t / 100
        c.segment((x, 0.33), (x, 0.27), color="ink", width=0.9)
        say(c, x, 0.14, str(t) + (r"\,\%" if t == 100 else ""))
