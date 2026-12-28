"""L5, Chapter 7, fig:l5-07-wrong-names (05-an-app-says-a-name.md). Wrong names in each hundred records. Strickfaden et al.
2020 (recordings with known birds): 82 of 862, 31 of 959, 366 of 745, 213 of 545. Goodman et al. 2025 (forest in Maine):
people 31 of 382, the app Merlin 30 of 222."""

from _l5_07 import PALE, w
from bhb.figlib import figure

ROWS = [("one beginner", 366, 745), ("two beginners", 213, 545), ("one expert", 82, 862), ("two experts", 31, 959), None,
        ("a trained person", 382 - 351, 382), ("the app", 222 - 192, 222)]
SHOWN = [49, 39, 10, 3, None, 8, 14]


@figure("l5-07-wrong-names", size=(w(1), 2.65), aspect="equal",
        alt="Six bars for the wrong names in each hundred. Recordings with known birds: one beginner 49, two beginners 39,"
            " one expert 10, two experts 3. Ten places in one forest: a trained person 8, the app 14.")
def wrong(c):
    c.view(0, w(1), 0, 2.65)
    x0, wide = 1.62, 3.0
    y = 2.18
    c.text((x0, 2.5), r"\strut recordings with known birds", pos="right", color="mutedtext")
    for row, n in zip(ROWS, SHOWN):
        if row is None:
            y -= 0.13
            c.text((x0, y), r"\strut ten places in one forest", pos="right", color="mutedtext")
            y -= 0.31
            continue
        name, bad, total = row
        v = 100 * bad / total
        assert round(v) == n, (name, v)
        c.polygon([(x0, y - 0.1), (x0 + wide, y - 0.1), (x0 + wide, y + 0.1), (x0, y + 0.1)], fill=PALE, color=None)
        c.polygon([(x0, y - 0.1), (x0 + wide * v / 100, y - 0.1), (x0 + wide * v / 100, y + 0.1), (x0, y + 0.1)], fill="accent", color=None)
        c.text((x0 - 0.06, y), r"\strut " + name, pos="left")
        c.text((x0 + wide + 0.12, y), r"\strut " + str(n), pos="right")
        y -= 0.3
