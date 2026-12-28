"""E1, Chapter 8, fig:e1-08-kestrels (06-costs-and-predictions.md). Gain and price of a larger brood in the kestrel.
Data: Daan, Deerenberg and Dijkstra 1996, ref daan1996: young that left the nest 2.95, 4.61, 6.35; parents found dead
that had died within a year 4 of 18, 10 of 30, 9 of 15."""

from _e1_08 import CODE, bars, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
W, H = 2.55, 2.45
BOX = (0.4, 0.5, 2.5, 2.1)
GROUPS = [["smaller"], ["unchanged"], ["larger"]]
FILLS = ["white", tint("ink", 0.7), "accent"]


@figure("e1-08-kestrels", size=(w(1), 2.85), panels=PANELS, cols=2,
        alt="Two bar charts for smaller, unchanged and larger broods. Left: 2.95, 4.61 and 6.35 young left the nest."
            " Right: 22, 33 and 60 percent of the dead parents had died within a year.")
def kestrels(a, b):
    for c in (a, b):
        c.view(0, W, 0, H)
        c.text((1.45, 0.14), "\\strut size of the brood")
    bars(a, BOX, 8, 2, [(g, v, f"{v:.2f}", f) for g, v, f in zip(GROUPS, (2.95, 4.61, 6.35), FILLS, strict=True)],
         "young that left the nest")
    a.caption = "the gain this year"
    bars(b, BOX, 80, 20, [(g, 100 * n / m, str(round(100 * n / m)), f)
                          for g, (n, m), f in zip(GROUPS, ((4, 18), (10, 30), (9, 15)), FILLS, strict=True)],
         "dead within a year (percent)")
    b.caption = "the price later"
