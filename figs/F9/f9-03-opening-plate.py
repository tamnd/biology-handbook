"""F9, Chapter 3, fig:f9-03-opening-plate. The pipe of Petrie, before and after the vinegar. Not to scale."""

from _f9_03 import CODE, animal, scatter, w, words  # noqa: F401
from bhb.figlib import figure, tint

X, HALF, LOW, TOP = 3.9, 1.1, 0.9, 6.1
SPOTS = scatter(14, lambda x, y: True, 0.54, 5, (X - HALF + 0.42, X + HALF - 0.42, LOW + 0.45, TOP - 1.1))
TURN = [(k * 137.5) % 360 for k in range(14)]


def field(p, alive):
    p.view(0, 7.8, 0, 7.2)
    p.circle((X, 3.6), 3.5, color="ink", width=1.4, fill=tint("ink", 0.95))
    p.path([(X - HALF, LOW + 0.3), (X - HALF + 0.3, LOW), (X + HALF - 0.3, LOW), (X + HALF, LOW + 0.3), (X + HALF, TOP - 0.7), (X - HALF, TOP - 0.7)], closed=True, fill="white", color="white", width=0.1)
    p.segment((X - HALF, TOP - 0.7), (X + HALF, TOP - 0.7), color="muted", width=0.9)
    p.path([(X - HALF, TOP), (X - HALF, LOW + 0.3), (X - HALF + 0.3, LOW), (X + HALF - 0.3, LOW), (X + HALF, LOW + 0.3), (X + HALF, TOP)],
           color="ink", width=1.6)
    for k, (x, y) in enumerate(SPOTS):
        r = (0.11, 0.13, 0.155)[k % 3]
        animal(p, x, y, TURN[k], r=r, fill=tint("ink", 0.3), color="ink", tail=alive, width=0.8)


@figure("f9-03-opening-plate", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two round fields, each with an upright glass pipe full of water. In field a small oval bodies lie in"
            " all directions, with short tails that show motion. In field b a red drop marked vinegar hangs above"
            " the same pipe, and the same bodies lie still, without tails.")
def plate(a, b):
    field(a, True)
    field(b, False)
    x, y, r = X, 6.35, 0.2
    b.spline([(x, y + 2.1 * r), (x + 0.62 * r, y + 0.85 * r), (x + r, y), (x + 0.7 * r, y - 0.72 * r), (x, y - r), (x - 0.7 * r, y - 0.72 * r),
              (x - r, y), (x - 0.62 * r, y + 0.85 * r)], color="accent", width=0.8, closed=True, fill="accent")
    words(b, 6.75, 6.75, ["vinegar"], color="accent")
    a.caption = "many move"
    b.caption = "all lie still"
