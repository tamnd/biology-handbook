"""F9, Chapter 14, fig:f9-14-opening-plate. The table of a historian: an account book, a letter, a slip, a printed page."""

import math

from _f9_14 import CODE, rect, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


def turned(cx, cy, wd, ht, deg):
    """The corners of a sheet that lies turned on the table, and a map from the sheet to the table."""
    a = math.radians(deg)

    def at(u, v):
        return cx + u * math.cos(a) - v * math.sin(a), cy + u * math.sin(a) + v * math.cos(a)

    return [at(-wd / 2, -ht / 2), at(wd / 2, -ht / 2), at(wd / 2, ht / 2), at(-wd / 2, ht / 2)], at


@figure("f9-14-opening-plate", size=(w(1), 3.05), aspect="equal",
        alt="A table seen from above. On it lie, with letters from a to d, an open account book, a letter with a "
            "round postmark, a small slip of thin paper, and a printed page with a short last line in colour. A "
            "magnifying glass lies between them.")
def plate(c):
    c.view(0, 15.87, 0, 9.15)
    rect(c, 0.05, 0.05, 15.82, 9.1, fill=tint("muted", 0.8), color="muted")
    # (a) the open account book: two pages with rows and a column of sums
    rect(c, 0.5, 4.35, 7.3, 8.75, fill=tint("muted", 0.45))
    for x0 in (0.65, 3.95):
        rect(c, x0, 4.5, x0 + 3.2, 8.6)
        for k in range(6):
            y = 8.0 - 0.58 * k
            c.segment((x0 + 0.3, y), (x0 + 2.1 - 0.25 * (k % 3), y), color="muted", width=1.6)
            c.segment((x0 + 2.5, y), (x0 + 2.9, y), color="muted", width=1.6)
        c.segment((x0 + 2.3, 4.75), (x0 + 2.3, 8.35), color="muted", width=0.7)
    words(c, 3.9, 3.85, ["(a)"], color="ink")
    # (b) the letter with its round postmark
    pts, at = turned(11.4, 6.75, 6.4, 3.3, -5)
    c.polygon(pts, fill="white", color="ink", width=1.0)
    for k in range(4):
        c.segment(at(-2.7, 1.05 - 0.6 * k), at(0.9 - 0.4 * (k % 2), 1.05 - 0.6 * k), color="muted", width=1.6)
    c.circle(at(2.05, 0.55), 0.78, color="ink", width=1.6)
    c.circle(at(2.05, 0.55), 0.52, color="ink", width=0.8)
    c.segment(at(1.7, 0.55), at(2.4, 0.55), color="ink", width=1.4)
    words(c, 11.2, 4.35, ["(b)"], color="ink")
    # (c) the small slip of thin paper
    pts, at = turned(2.5, 2.05, 2.5, 1.5, 9)
    c.polygon(pts, fill="white", color="muted", width=0.9)
    for u0, u1, v in ((-0.9, 0.1, 0.35), (-0.8, 0.7, 0.0), (-0.9, -0.2, -0.35)):
        c.spline([at(u0 + (u1 - u0) * k / 6, v + (0.09 if k % 2 else -0.09)) for k in range(7)], color="ink", width=1.0)
    words(c, 2.5, 0.7, ["(c)"], color="ink")
    # the magnifying glass
    c.segment((6.35, 1.75), (5.1, 0.6), color="ink", width=5.0)
    c.circle((7.05, 2.4), 0.95, color="ink", width=2.4, fill="white")
    # (d) the printed page: two columns and, at the foot, the line of thanks
    rect(c, 9.2, 0.35, 14.6, 3.75)
    c.segment((10.2, 3.35), (13.6, 3.35), color="ink", width=2.4)
    for x0 in (9.6, 12.05):
        for k in range(4 if x0 > 10 else 5):
            c.segment((x0, 2.8 - 0.45 * k), (x0 + 2.1, 2.8 - 0.45 * k), color="muted", width=1.6)
    c.segment((12.05, 1.0), (13.45, 1.0), color="accent", width=2.6)
    words(c, 15.15, 2.05, ["(d)"], color="ink")
