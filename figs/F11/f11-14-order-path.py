"""F11, Chapter 14, fig:order-path. The way of one order of DNA, without any detail of the check."""

from _f11_14 import CODE, box, mid, parcel, sheet, w  # noqa: F401
from _f11_table import person
from bhb.figlib import figure, tint


@figure("f11-14-order-path", size=(w(1), 3.1), aspect="equal",
        alt="A path from left to right. A form, labelled: an order. An arrow leads to a box with two questions: who is "
            "ordering, and what is ordered? From there an arrow goes up to a parcel, labelled: most orders are sent. "
            "Another goes down to a person on a chair, labelled: a person takes a second look. From the person three "
            "arrows lead to three boxes: sent; asked for more; refused, with reasons. A dashed arrow goes from the last "
            "box back to the order along the foot and reads: a right to ask again.")
def order_path(c):
    law = tint("series5", 0.86)
    sheet(c, 0.42, 1.78, 0.5, 0.64, rows=5)
    mid(c, 0.42, 1.28, "an order")
    c.segment((0.72, 1.78), (1.08, 1.78), color="ink", width=1.1, arrow="->")
    box(c, 1.12, 1.4, 2.42, 2.16, fill=law, width=1.0)
    mid(c, 1.77, 1.78, ["who is ordering,", "and what", "is ordered?"])
    c.path([(1.77, 2.16), (1.77, 2.72), (2.72, 2.72)], color="ink", width=1.6, arrow="->")
    parcel(c, 3.02, 2.72, 1.05)
    mid(c, 4.2, 2.72, "most orders are sent")
    c.segment((2.42, 1.78), (2.76, 1.6), color="ink", width=0.9, arrow="->")
    person(c, 3.08, 1.02, 0.56, skin="c", hair="black", cut="short", cloth=0.7)
    mid(c, 3.02, 0.78, ["a person takes", "a second look"])
    for y, name in ((2.12, ["sent"]), (1.58, ["asked for more"]), (1.0, ["refused,", "with reasons"])):
        c.segment((3.4, 1.58), (3.98, y), color="ink", width=0.9, arrow="->")
        h = 0.14 if len(name) == 1 else 0.21
        box(c, 4.02, y - h, 5.24, y + h, fill="white", width=0.9)
        mid(c, 4.63, y, name)
    c.path([(4.63, 0.79), (4.63, 0.36), (0.42, 0.36), (0.42, 1.14)], color="ink", width=1.0, arrow="->", dash="dashed")
    mid(c, 2.5, 0.2, "a right to ask again")
