"""E1, Chapter 4, fig:e1-04-replica-plates (05-the-velvet-copy.md). What the two accounts predict for three prints of
one plate with a velvet stamp. The places are made up."""

import math

from _e1_04 import CODE, PALE, dish, sheet, w, words  # noqa: F401
from bhb.figlib import figure

R = 0.95
HIDDEN = [(-0.45, 0.35), (0.3, 0.55), (0.5, -0.25), (-0.2, -0.5)]
CONTACT = [
    [(-0.6, 0.1), (0.1, 0.6), (0.55, 0.3), (0.15, -0.45)],
    [(-0.3, 0.6), (-0.1, 0.0), (0.6, -0.1), (-0.55, -0.35), (0.3, -0.6)],
    [(-0.65, 0.25), (0.45, 0.6), (0.2, 0.05), (-0.35, -0.6)],
]
STRAY = [None, (-0.62, -0.12), None]


@figure("e1-04-replica-plates", size=(w(1), 6.4 / 2.54), aspect="equal",
        alt="On the left a grey dish, labelled first plate, no phage, with four small rings that mark hidden families."
            " An arrow labelled velvet leads to two rows of three dishes each. The upper row is labelled if contact"
            " makes them: each dish has four or five dots, at places that differ from dish to dish. The lower row is"
            " labelled if they were there before: each dish has dots in the accent colour at the same four places as"
            " the rings of the first plate, plus one stray dot in one dish.")
def replica_plates(c):
    sheet(c, 13.4, 6.4)
    x, y = 1.75, 3.3
    c.circle((x, y), 1.2, color="ink", width=1.0, fill=PALE)
    for px, py in HIDDEN:
        c.circle((x + 1.2 * px, y + 1.2 * py), 0.13, color="accent", width=1.0)
    words(c, x, 1.7, "first plate,")
    words(c, x, 1.28, "no phage")
    c.arrow((3.2, y), (5.3, y), color="ink", width=1.2)
    words(c, 4.25, y + 0.3, "velvet")
    for top, title, hot in ((6.15, "if contact makes them", False), (2.95, "if they were there before", True)):
        cy = top - 0.35 - R
        words(c, 9.4, top, title)
        for j in range(3):
            cx = 6.8 + 2.6 * j
            dish(c, cx, cy, R)
            for px, py in HIDDEN if hot else CONTACT[j]:
                c.point((cx + R * px, cy + R * py), color="accent" if hot else "ink", r=2.4)
            if hot and STRAY[j]:
                c.point((cx + R * STRAY[j][0], cy + R * STRAY[j][1]), color="ink", r=2.4)
    assert all(math.hypot(*p) < 0.85 for p in HIDDEN)
