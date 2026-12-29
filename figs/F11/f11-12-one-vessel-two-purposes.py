"""F11, Chapter 12, fig:one-vessel-two-purposes. The test of purpose in Article I of the treaty of 1972."""

from _f11_12 import CODE, box, cross, hx, mid, stone, tint, vessel, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f11-12-one-vessel-two-purposes", size=(w(1), 2.6), aspect="equal",
        alt="In the middle a large plain vessel with the words: the same vessel. An arrow leads to a box with "
            "the question: what for? Two ways leave the box. The upper way reads: to prevent, protect "
            "or heal, and leads to three small drawings: a vaccine bottle, a loaf and a cup, a hospital "
            "with a cross; the word allowed stands beside them. The lower way reads: no peaceful reason, "
            "and leads to an empty box with a dashed edge and the word: banned.")
def one_vessel(c):
    vessel(c, 0.5, 0.75, 1.3)
    mid(c, 0.5, 0.52, ("the same", "vessel"))
    c.segment((0.98, 1.4), (1.3, 1.4), color="ink", width=1.4, arrow="->")
    c.rounded_rect(1.34, 1.2, 2.16, 1.6, 0.08, color="ink", width=1.4, fill="white")
    mid(c, 1.75, 1.4, "what for?")
    c.path([(1.75, 1.6), (1.75, 2.0), (3.42, 2.0)], color="ink", width=1.4, arrow="->")
    c.path([(1.75, 1.2), (1.75, 0.6), (3.42, 0.6)], color="ink", width=1.4, arrow="->")
    words(c, 1.8, 2.36, ("to prevent,", "protect or heal"))
    words(c, 1.8, 0.4, ("no peaceful", "reason"))
    c.rounded_rect(3.46, 1.36, 5.27, 2.55, 0.08, color="ink", width=1.0, fill=tint("series4", 0.85))
    mid(c, 4.365, 1.52, "allowed")
    # a vaccine bottle
    x, y = 3.82, 1.78
    c.rounded_rect(x - 0.13, y, x + 0.13, y + 0.4, 0.05, color="ink", width=1.0, fill="white")
    box(c, x - 0.07, y + 0.4, x + 0.07, y + 0.5, fill=tint("ink", 0.5))
    box(c, x - 0.13, y + 0.12, x + 0.13, y + 0.27, fill=tint("series4", 0.5), width=0.8)
    # a loaf and a cup
    x = 4.33
    c.spline([(x - 0.2, y + 0.27), (x - 0.21, y + 0.4), (x - 0.08, y + 0.5), (x + 0.08, y + 0.5), (x + 0.21, y + 0.4),
              (x + 0.2, y + 0.27)], closed=True, color="ink", width=1.0, fill=hx("E3D8C6"))
    c.path([(x - 0.11, y), (x + 0.09, y), (x + 0.12, y + 0.2), (x - 0.14, y + 0.2)], closed=True, color="ink", width=1.0,
           fill="white")
    # a hospital
    x = 4.9
    box(c, x - 0.24, y, x + 0.24, y + 0.5, fill="white")
    cross(c, x, y + 0.37, 0.07)
    for k in (-0.14, 0.0, 0.14):
        box(c, x + k - 0.04, y + 0.12, x + k + 0.04, y + 0.22, fill=tint("ink", 0.7), width=0.6)
    # nothing is drawn in the box that is banned
    c.rounded_rect(3.46, 0.2, 5.27, 1.0, 0.08, color="ink", width=1.4, dash="dashed", fill="white")
    mid(c, 4.365, 0.6, "banned")
