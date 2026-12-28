"""F2, Chapter 3, fig:opening-plate. Two dangerous elements, sodium and chlorine, join to make safe table salt."""

from _f2_03 import w
from _f2_kit import lines
from bhb.figlib import figure, tint

WIDE = 1.4


def box(c, cx, title, note):
    c.rounded_rect(cx - WIDE / 2, 0.0, cx + WIDE / 2, 1.85, 0.1, color="ink", width=1.0)
    c.text((cx, 1.67), title)
    lines(c, (cx, 0.27), note)


@figure("f2-03-opening-plate", size=(w(1), 2.1),
        alt="Three boxes in a row, joined by arrows. On the left, a jar of soft grey sodium metal under oil, marked"
            " danger: it burns in water. In the middle, a flask of pale green chlorine gas, marked danger: it was used"
            " as a poison. On the right, a small heap of white table salt on a plate, marked safe: the salt of your"
            " food and your blood. A plus sign stands between the first two boxes and an arrow leads to the third.")
def opening_plate(c):
    x1, x2, x3 = 0.7, 2.55, 4.55
    box(c, x1, "sodium", r"danger:\\burns in water")
    box(c, x2, "chlorine", r"danger:\\a poison gas")
    box(c, x3, "table salt", r"safe: in your\\food and blood")
    # a jar of sodium under oil
    c.polygon([(x1 - 0.26, 0.6), (x1 + 0.26, 0.6), (x1 + 0.26, 1.16), (x1 - 0.26, 1.16)], color=None,
              fill=tint("membrane", 0.7))
    c.path([(x1 - 0.26, 1.4), (x1 - 0.26, 0.6), (x1 + 0.26, 0.6), (x1 + 0.26, 1.4)], width=1.0)
    c.segment((x1 - 0.32, 1.42), (x1 + 0.32, 1.42), width=1.6)
    c.polygon([(x1 - 0.15, 0.66), (x1 + 0.13, 0.64), (x1 + 0.17, 0.84), (x1 + 0.02, 0.93), (x1 - 0.13, 0.86)],
              width=0.8, fill=tint("ink", 0.6))
    # a flask of chlorine gas
    flask = [(x2 - 0.1, 1.42), (x2 - 0.1, 1.12), (x2 - 0.38, 0.6), (x2 + 0.38, 0.6), (x2 + 0.1, 1.12), (x2 + 0.1, 1.42)]
    c.polygon(flask, color=None, fill=tint("plastid", 0.75))
    c.path(flask, width=1.0)
    c.segment((x2 - 0.13, 1.44), (x2 + 0.13, 1.44), width=1.6)
    # a heap of salt on a plate
    c.spline([(x3 - 0.36, 0.7), (x3 - 0.18, 0.84), (x3, 1.05), (x3 + 0.18, 0.84), (x3 + 0.36, 0.7)], width=1.0)
    c.path([(x3 - 0.55, 0.72), (x3 - 0.42, 0.62), (x3 + 0.42, 0.62), (x3 + 0.55, 0.72)], width=1.0)
    c.segment((x3 - 0.55, 0.7), (x3 + 0.55, 0.7), width=0.8)
    for dx, y in ((0, 0.93), (-0.12, 0.8), (0.1, 0.82), (-0.02, 0.76), (0.22, 0.75), (-0.24, 0.75)):
        c.polygon([(x3 + dx - 0.02, y), (x3 + dx + 0.02, y), (x3 + dx + 0.02, y + 0.04), (x3 + dx - 0.02, y + 0.04)],
                  width=0.4)
    c.text(((x1 + x2) / 2, 1.0), "+")
    c.arrow((x2 + WIDE / 2 + 0.06, 1.0), (x3 - WIDE / 2 - 0.06, 1.0), width=1.1)
