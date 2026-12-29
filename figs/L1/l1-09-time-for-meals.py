"""L1, Chapter 9, fig:l1-09-time-for-meals (03-how-much-one-eater-eats.md). One day of a ladybird at four numbers of aphids."""

import numpy as np

from _l1_09 import CODE, GREEN, aphid, ladybird, leaf, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.35
PANELS = 4
DAY, SEARCH, HANDLING = 660, 100, 10            # minutes in a day, minutes to search the plant once, minutes for one aphid
LEAVES = ((0.0, 0.50, 0.66, 28), (0.0, 0.62, 0.62, 154), (0.0, 1.02, 0.56, 32), (0.0, 1.14, 0.52, 150), (0.0, 1.46, 0.42, 88))


def day(c, n):
    """A plant with n aphids and one ladybird, and the bar of the day under it."""
    c.view(-0.66, 0.66, 0, 2.05)
    meals = n * DAY / SEARCH / (1 + n / SEARCH * HANDLING)
    assert abs(meals - round(meals)) < 1e-9
    c.segment((0, 0.44), (0, 1.48), color=GREEN, width=2.0)
    spots = []
    for x, y, s, a in LEAVES:
        leaf(c, x, y, s, a, 1.15, width=0.7, stalk=0, veins=False)
        t = np.radians(a)
        for u in (0.26, 0.42, 0.58, 0.74):
            for v in (0.10, 0.0, -0.10):
                spots.append((x + s * (u * np.cos(t) - v * np.sin(t)), y + s * (u * np.sin(t) + v * np.cos(t))))
    order = np.argsort((np.arange(len(spots)) * 23 + 11) % len(spots))
    beetle = (0.30, 0.67)
    free = [spots[k] for k in order if np.hypot(spots[k][0] - beetle[0], spots[k][1] - beetle[1]) > 0.17]
    assert len(free) >= n, len(free)
    for x, y in free[:n]:
        c.circle((x, y), 0.026, fill="ink", color=None, n=12)
    ladybird(c, *beetle, 0.26, 28, width=0.6)
    x0, long = -0.58, 1.16
    rect(c, x0, 0.16, x0 + long, 0.32, fill="white", color="ink", width=0.8)
    rect(c, x0, 0.16, x0 + long * meals * HANDLING / DAY, 0.32, fill="accent", color="ink", width=0.8)
    say(c, 0, 0.04, f"{round(meals)} meals")
    say(c, 0, 1.96, "1 aphid" if n == 1 else f"{n} aphids")


@figure("l1-09-time-for-meals", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels with the same plant and one ladybird. Under each plant a bar stands for one day of 660 minutes, with the part for meals filled. Panel a: 1 aphid, 6 meals, 60 minutes filled."
            " Panel b: 5 aphids, 22 meals, 220 minutes filled. Panel c: 20 aphids, 44 meals, 440 minutes filled. Panel d: 50 aphids, 55 meals, 550 minutes filled.")
def time_for_meals(c1, c2, c3, c4):
    for c, n, minutes in ((c1, 1, 60), (c2, 5, 220), (c3, 20, 440), (c4, 50, 550)):
        day(c, n)
        c.caption = f"{minutes} min"
