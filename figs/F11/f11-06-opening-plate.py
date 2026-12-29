"""F11, Chapter 6, fig:opening-plate. Two rooms and one word: a patient with a bag of cells, and a table with a closed
dish and nobody on the chair."""

import _f11_table as t
from _f11_06 import CODE, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f11-06-opening-plate", size=(w(1), 3.1), aspect="equal",
        alt="Two rooms with a wall between them. In the left room a person with a headscarf sits in a chair "
            "beside a bag on a stand. The words read: a change in the blood of one person. In the right room "
            "stands a table with a closed round dish on it, and an empty chair behind it. The words read: a "
            "change in an embryo. A sign over both rooms reads: gene editing.")
def opening_plate(c):
    s, y = 1.05, 0.42
    box(c, 0.02, y, 5.27, 2.62, fill="white", width=1.4)
    c.path([(2.58, y), (2.71, y), (2.71, 2.62), (2.58, 2.62)], closed=True, color="ink", width=1.0, fill=t.hx("E4E6EA"))
    c.segment((2.05, 2.62), (2.05, 2.72), color="ink", width=1.0)
    c.segment((3.24, 2.62), (3.24, 2.72), color="ink", width=1.0)
    c.rounded_rect(1.72, 2.72, 3.57, 3.02, 0.06, color="ink", width=1.4, fill="white")
    mid(c, 2.645, 2.87, "gene editing")
    # the left room: a person in a chair, and a bag on a stand
    t.patient(c, 0.95, y, s)
    x = 1.88
    c.segment((x, y + 0.05), (x, 2.42), color="ink", width=2.0)
    c.path([(x - 0.24, y + 0.02), (x + 0.24, y + 0.02), (x + 0.03, y + 0.12), (x - 0.03, y + 0.12)], closed=True,
           color="ink", width=0.8, fill="muted")
    c.path([(x - 0.02, 2.42), (x + 0.2, 2.42), (x + 0.2, 2.33)], color="ink", width=1.6)
    c.rounded_rect(x + 0.05, 1.83, x + 0.35, 2.33, 0.05, color="ink", width=1.0, fill="white")
    c.rounded_rect(x + 0.08, 1.86, x + 0.32, 2.15, 0.04, color="series1", width=0.6, fill=tint("series1", 0.5))
    c.spline([(x + 0.2, 1.83), (x + 0.18, 1.45), (x - 0.12, 1.15), (x - 0.42, 1.3), (1.16, y + 1.1 * s)], color="ink",
             width=1.1)
    # the right room: an empty chair, a table and a closed round dish
    t.empty_chair(c, 3.98, y, s)
    t.table(c, 2.98, 4.98, y + 0.06 * s, s)
    top = y + 1.15 * s
    for h, fill in ((0.0, "white"), (0.09, t.hx("EEF3F8"))):
        c.path(t._oval(3.98, top + h, 0.28, 0.085), closed=True, color="ink", width=1.0, fill=fill)
        if not h:
            c.path([(3.7, top), (4.26, top), (4.26, top + 0.09), (3.7, top + 0.09)], closed=True, color="white",
                   width=0.2, fill="white")
            for d in (-0.28, 0.28):
                c.segment((3.98 + d, top), (3.98 + d, top + 0.09), color="ink", width=1.0)
    mid(c, 1.3, 0.2, "a change in the blood of one person")
    mid(c, 3.99, 0.2, "a change in an embryo")
