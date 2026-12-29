"""F9, Chapter 2, fig:f9-02-timeline. Seven dated documents between 1200 and 1700, on a line with equal steps."""

from _f9_02 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure

X0, UNIT = 0.9, 14.0 / 500
AXIS = 3.6


def at(year):
    return X0 + UNIT * (year - 1200)


ABOVE = [(1242, "Ibn al-Nafis", 2.08), (1543, "Vesalius", 7.6), (1559, "Colombo", 9.95), (1603, "Fabricius", 12.3),
         (1661, "Malpighi", 14.65)]
BELOW = [(1553, "Servetus", 10.5), (1628, "Harvey", 13.45)]
GAP = 1628 - 1242
assert GAP == 386


@figure("f9-02-timeline", size=(w(1), 2.45), aspect="equal",
        alt="A time line from 1200 to 1700 with a tick at each hundred years. Red dots with names in equal boxes: Ibn "
            "al-Nafis 1242, Vesalius 1543, Servetus 1553, Colombo 1559, Fabricius 1603, Harvey 1628, Malpighi 1661. A "
            "measure below the line shows 386 years from 1242 to 1628.")
def timeline(c):
    c.view(0, 15.87, 0, 7.35)
    c.segment((X0, AXIS), (at(1700), AXIS), color="ink", width=1.2)
    for y in range(1200, 1701, 100):
        c.segment((at(y), AXIS), (at(y), AXIS - 0.18), color="ink", width=1.0)
        words(c, at(y), AXIS - 0.55, [str(y)])
    for year, name, x in ABOVE:
        c.segment((at(year), AXIS), (x, 5.6), color="muted", width=0.9)
        box(c, x, 6.2, 2.25, 1.2, [name, str(year)], color="ink")
    for year, name, x in BELOW:
        c.segment((at(year), AXIS), (x, 2.3), color="muted", width=0.9)
        box(c, x, 1.7, 2.25, 1.2, [name, str(year)], color="ink")
    for year, _, _ in ABOVE + BELOW:
        c.circle((at(year), AXIS), 0.12, color="ink", width=0.7, fill="accent")
    a, b = at(1242), at(1628)
    c.segment((a, 0.5), (b, 0.5), color="accent", width=1.4)
    c.segment((a, 0.25), (a, 0.75), color="accent", width=1.4)
    c.segment((b, 0.25), (b, 0.75), color="accent", width=1.4)
    words(c, 5.6, 0.95, ["386 years"], color="ink")
