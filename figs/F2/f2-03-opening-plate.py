"""F2, Chapter 3, fig:opening-plate. Two dangerous elements, sodium and chlorine, join to make safe table salt."""

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def box(c, cx, title, note):
    c.rounded_rect(cx - 0.85, -0.75, cx + 0.85, 0.95, 0.12, color="ink", width=0.9)
    c.text((cx, 0.62), title, pos="center")
    c.text((cx, -0.5), note, pos="center", size="footnotesize", color="mutedtext")


@figure("f2-03-opening-plate", size=(w(1), 2.3), aspect="auto",
        alt="Three boxes in a row, joined by arrows. On the left, a jar of soft grey sodium metal under oil, marked"
            " danger: it burns in water. In the middle, a flask of pale green chlorine gas, marked danger: it was used"
            " as a poison. On the right, a small heap of white table salt on a plate, marked safe: the salt of your"
            " food and your blood. A plus sign stands between the first two boxes and an arrow leads to the third.")
def opening_plate(c):
    box(c, 0.0, "sodium", "danger: burns in water")
    box(c, 3.0, "chlorine", "danger: a poison gas")
    box(c, 6.4, "table salt", "safe: in your food and blood")
    # a jar of sodium under oil
    c.rounded_rect(-0.35, -0.18, 0.35, 0.42, 0.06, color="ink", width=0.8)
    c.rounded_rect(-0.35, -0.18, 0.35, 0.14, 0.06, color="ink", width=0.6, fill=tint("ink", 0.8))
    c.circle((0.0, 0.0), 0.09, color="ink", width=0.7, fill=tint("ink", 0.5))
    # a flask of chlorine gas
    c.path([(2.78, 0.42), (2.78, 0.1), (2.6, -0.2), (3.4, -0.2), (3.22, 0.1), (3.22, 0.42)], color="ink", width=0.8)
    c.path([(2.66, -0.08), (3.34, -0.08)], color="ink", width=0.6, dash="dashed")
    c.point((2.85, -0.12), color="ink", r=1.0)
    c.point((3.1, -0.14), color="ink", r=1.0)
    # a heap of salt on a plate
    c.path([(5.95, -0.2), (6.85, -0.2)], color="ink", width=0.8)
    c.path([(6.1, -0.2), (6.4, 0.18), (6.7, -0.2)], color="ink", width=0.8)
    # plus and arrow
    c.text((1.5, 0.1), "+", pos="center")
    c.arrow((4.1, 0.1), (5.45, 0.1), color="ink", width=1.0)
