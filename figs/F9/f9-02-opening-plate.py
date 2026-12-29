"""F9, Chapter 2, fig:f9-02-opening-plate. Galen's garden, and the same garden with a way back. Not to scale."""

from _f9_02 import CODE, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [1.3, 2.7, 4.1, 5.5]
X0, X1 = 2.55, 6.1


def plant(c, x, y):
    """A plant of a bed seen from above."""
    c.circle((x, y), 0.15, color="ink", width=0.8, fill="white")


def garden(c, back):
    c.view(0, 7.75, 0, 6.6)
    end = 7.1 if back else X1 + 0.15
    for lo, hi in zip(ROWS, ROWS[1:]):
        rect(c, X0 + 0.45, lo + 0.36, X1, hi - 0.36, fill=tint("ink", 0.88), color="muted", width=0.8)
        for k in range(6):
            plant(c, 3.3 + 0.5 * k, (lo + hi) / 2)
    c.segment((1.5, 3.4), (X0, 3.4), color="ink", width=4.0)
    c.segment((X0, ROWS[0]), (X0, ROWS[-1]), color="ink", width=4.0)
    for y in ROWS:
        c.segment((X0, y), (end, y), color="ink", width=1.8)
    if back:
        c.path([(7.1, ROWS[-1]), (7.1, 0.35), (0.85, 0.35), (0.85, 2.62)], color="accent", width=3.0, arrow="->")
        c.arrow((4.6, 0.35), (4.0, 0.35), color="accent", width=3.0)
        c.circle((0.85, 3.4), 0.72, color="ink", width=1.3, fill="white")
        words(c, 0.85, 3.4, ["pump"], color="ink")
    else:
        for k, y in enumerate(ROWS):
            for x in (3.55, 4.55, 5.55):
                if k < 3:
                    c.arrow((x, y + 0.05), (x, y + 0.5), color="muted", width=1.0)
                if k > 0:
                    c.arrow((x, y - 0.05), (x, y - 0.5), color="muted", width=1.0)
        box(c, 0.85, 3.4, 1.4, 1.1, ["spring"], color="ink")
    c.caption = "the water comes back" if back else "the beds drink the water"


@figure("f9-02-opening-plate", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two plans of the same garden side by side, with plants as small circles in its beds. In garden a, a wide channel comes from a box marked spring and"
            " gives off four small channels between the beds. The small channels end in the soil, and short arrows go"
            " from them into the beds. No water comes back. In garden b the same four channels run on past the beds and"
            " join in a red channel, which leads along the bottom back to a round pump at the left.")
def plate(a, b):
    garden(a, False)
    garden(b, True)
