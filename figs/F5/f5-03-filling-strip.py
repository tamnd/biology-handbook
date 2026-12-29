"""F5, Chapter 3, fig:f5-03-filling-strip. Egrets on a rice field: how a number finds its level. The numbers are made up
and stand in the mechanism of the section: 60 arrive per hour, and each one leaves at the rate 0.5 per hour."""

from _f5_03 import CODE, egret, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:f5-03-filling
K, G, EACH = 60, 0.5, 10

ALT = ("Four panels of a water field with egrets, where one drawn bird stands for ten. In each panel an arrow of the same"
       " width comes in from the left, marked 60. Panel a, no birds and no arrow out. Panel b, 6 birds and a thin arrow"
       " out marked 30. Panel c, 9 birds and a wider arrow out marked 45. Panel d, 12 birds and an arrow out as wide as"
       " the arrow in, marked 60.")
FX0, FX1, FY0, FY1 = 0.62, 1.9, 0.06, 1.24
PLACES = [(FX0 + 0.17 + 0.29 * k + 0.05 * (row % 2), FY0 + 0.05 + 0.38 * row) for row in range(3) for k in range(4)]
ORDER = (5, 2, 8, 11, 0, 6, 3, 9, 4, 1, 10, 7)


def flow(c, x0, x1, y, size):
    """A broad arrow; its shaft is 0.003 inch wide for each bird per hour."""
    h = 0.003 * size / 2
    head = 0.15
    c.polygon([(x0, y - h), (x1 - head, y - h), (x1 - head, y - h - 0.05), (x1, y), (x1 - head, y + h + 0.05),
               (x1 - head, y + h), (x0, y + h)], width=0.7, fill=tint("ink", 0.7))
    c.label(((x0 + x1) / 2 - 0.02, y + h + 0.05), str(size), pos="above")


def moment(c, birds, caption):
    c.view(0, 2.52, 0, 1.3)
    c.rounded_rect(FX0, FY0, FX1, FY1, 0.05, color="muted", width=0.7, fill=tint("ink", 0.93))
    drawn = sorted(ORDER[:birds // EACH], key=lambda i: -PLACES[i][1])
    for i, (x, y) in enumerate(PLACES):
        if i not in drawn:
            c.segment((x - 0.1, y + 0.02), (x + 0.07, y + 0.02), color="muted", width=0.4)
    for i in drawn:
        x, y = PLACES[i]
        c.segment((x - 0.09, y - 0.005), (x + 0.08, y - 0.005), color="muted", width=0.4)
        egret(c, x + 0.02, y, 0.32, width=0.7, face=1 if i % 3 else -1)
    flow(c, 0.02, 0.56, 0.62, K)
    out = G * birds
    if out:
        flow(c, 1.96, 2.5, 0.62, round(out))
    c.caption = caption


@figure("f5-03-filling-strip", size=(w(1), 3.4), panels=PANELS, cols=2, alt=ALT)
def strip(a, b, d, e):
    moment(a, 0, "no bird is there")
    moment(b, 60, "60 birds")
    moment(d, 90, "90 birds")
    moment(e, 120, "120 birds")
