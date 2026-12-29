"""F11, Chapter 11, fig:reports-and-silence. Two made-up departments: near misses that were and were not reported."""

from _f11_11 import CODE, mid, w, words  # noqa: F401
from bhb.figlib import figure

PITCH, TOP = 0.215, 2.1


def crowd(c, x0, columns, total, filled):
    for k in range(total):
        i, j = k % columns, k // columns
        c.circle((x0 + PITCH * i, TOP - PITCH * j), 0.072, color="ink", width=1.0,
                 fill="series4" if k < filled else "white")


@figure("f11-11-reports-and-silence", size=(w(1), 3.0), aspect="equal",
        alt="Two panels of small circles, each circle one near miss. (a) Department A has 40 circles, 36 of them "
            "filled. (b) Department B has 120 circles, 12 of them filled. Filled means reported, hollow means that "
            "nobody heard of it.")
def reports(c):
    crowd(c, 0.42, 5, 40, 36)
    crowd(c, 2.1, 15, 120, 12)
    mid(c, 0.85, 2.42, "(a)~Department A")
    mid(c, 3.6, 2.42, "(b)~Department B")
    mid(c, 0.85, 0.26, ("40 near misses,", "36 reports"))
    mid(c, 3.6, 0.26, ("120 near misses,", "12 reports"))
    c.circle((0.9, -0.12), 0.072, color="ink", width=1.0, fill="series4")
    words(c, 1.0, -0.12, "reported")
    c.circle((2.5, -0.12), 0.072, color="ink", width=1.0, fill="white")
    words(c, 2.6, -0.12, "nobody heard of it")
