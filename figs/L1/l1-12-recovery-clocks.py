"""L1, Chapter 12, fig:l1-12-recovery-clocks. The time until 90 percent of the value of an old forest for groups of
properties [@poorter2021]."""

from _l1_12 import CODE, frame, rect, w  # noqa: F401
from bhb.figlib import figure, tint

BARS = [(0, 10, ["soil"]), (0, 25, ["how the", "plants work"]), (25, 60, ["structure and", "number of species"]), (120, None, ["mass and", "which species"])]


@figure("l1-12-recovery-clocks", size=(w(1), 2.55), aspect="auto",
        alt="A chart with a time axis from 0 to 140 years and four horizontal bars. Soil: from 0 to 10 years. How the plants work: from 0 to 25 years. Structure and number of species: from 25"
            " to 60 years. Mass and which species: a bar that begins at 120 years and ends with an arrow to the right, for more than 120 years.")
def recovery_clocks(c):
    c.view(-48, 158, -1.0, 4.1)
    frame(c, (0, 140), (0, 4), xname="years after farming stopped", xticks=(0, 20, 40, 60, 80, 100, 120, 140), over=(0.03, 0.0))
    for k, (a, b, name) in enumerate(BARS):
        y = 3.5 - k
        green = tint("plastid", 0.62 - 0.14 * k)
        if b is None:
            c.polygon([(a, y - 0.26), (143, y - 0.26), (143, y - 0.42), (155, y), (143, y + 0.42), (143, y + 0.26), (a, y + 0.26)], fill=green, color="ink", width=0.8)
        else:
            rect(c, a, y - 0.26, b, y + 0.26, fill=green, color="ink", width=0.8)
        for j, one in enumerate(name):
            c.text((-3, y + 0.17 * (len(name) - 1) - 0.36 * j), "\\strut " + one, pos="left")
