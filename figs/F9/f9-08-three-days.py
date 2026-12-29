"""F9, Chapter 8, fig:f9-08-three-days. Four days in May 1952, after the notebooks as read by Sponsel and Sutton. The
films are signs; nothing is copied from a photograph."""

import math

from _f9_08 import CODE, film, rect, w, words  # noqa: F401
from bhb.figlib import figure


def sheet(c, x, y):
    rect(c, x - 1.25, y - 1.4, x + 1.25, y + 1.4, fill="white", color="ink", width=1.0)
    for k in (0, 3, 5, 6):  # no line behind the words
        c.segment((x - 1.05, y + 1.0 - 0.36 * k), (x + 1.05, y + 1.0 - 0.36 * k), color="light", width=0.7)
    words(c, x, y + 0.42, ["34 \\AA"], color="ink")
    words(c, x, y - 0.35, ["10 layers"], color="ink")


def camera(c, x, y):
    rect(c, x - 1.45, y - 0.5, x - 0.85, y + 0.5, fill="muted", color="ink", width=1.0)
    c.path([(x - 0.8 + 0.8 * k / 40, y + 0.12 * math.sin(k * math.pi / 5)) for k in range(41)], color="accent", width=1.2)
    c.segment((x + 0.15, y - 0.75), (x + 0.15, y + 0.75), color="ink", width=1.6)
    rect(c, x + 0.0, y + 0.75, x + 0.3, y + 1.0, fill="white", color="ink", width=1.0)
    rect(c, x + 0.0, y - 1.0, x + 0.3, y - 0.75, fill="white", color="ink", width=1.0)
    for a in (0.5, 0.0, -0.5):
        c.arrow((x + 0.3, y + 0.35 * a), (x + 1.1, y + 1.3 * a), color="accent", width=0.9)
    c.segment((x + 1.3, y - 1.1), (x + 1.3, y + 1.1), color="ink", width=2.2)


STEPS = [(["2 May", "morning"], ["Photograph 49"]), (["2 May"], ["She measures"]),
         (["2 May", "evening"], ["Same fibre again"]), (["6 May"], ["Photograph 51"])]


@figure("f9-08-three-days", size=(w(1), 2.0), aspect="equal",
        alt="A strip of four panels with arrows between them. Panel a, 2 May, morning: a film, number 49, with a cross and"
            " only one arc. Panel b, the same day: a sheet with the words 34 Å and 10 layers. Panel c, 2 May, evening: a"
            " fibre in front of an X-ray tube. Panel d, 6 May: a film, number 51, with a cross and two arcs.")
def three_days(c):
    c.view(0, 15.87, 0, 6.0)
    y = 2.75
    for k, (day, what) in enumerate(STEPS):
        x = 1.75 + 4.12 * k
        words(c, x, 5.2, [f"({'abcd'[k]}) " + ", ".join(day)], color="ink")
        words(c, x, 0.55, what, color="ink")
        if k < 3:
            c.arrow((x + 1.75, y), (x + 2.4, y), color="muted", width=1.4)
    film(c, 1.75, y, 2.8, arcs=(1,), dy=-0.38)
    sheet(c, 5.87, y)
    camera(c, 9.99, y)
    film(c, 14.11, y, 2.8)
