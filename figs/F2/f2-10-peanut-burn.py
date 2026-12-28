"""F2, Chapter 10, fig:peanut-burn. The home calorimeter for a peanut."""

from _f2_10 import CODE, CORK, SKIN, can, flame, peanut, thermometer, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def hand(c, x, y):
    """A hand that holds a long lighter; the flame of the lighter is at (x, y)."""
    flame(c, x, y, 0.13)
    c.path([(x + 0.01, y - 0.01), (x + 0.6, y - 0.1)], width=1.8)
    c.polygon([(x + 0.55, y - 0.03), (x + 1.2, y - 0.14), (x + 1.18, y - 0.28), (x + 0.55, y - 0.17)],
              fill=tint("energy", 0.6), width=0.8)
    c.spline([(x + 0.72, y - 0.02), (x + 0.95, y + 0.06), (x + 1.2, y + 0.02), (x + 1.45, y - 0.08), (x + 1.45, y - 0.34),
              (x + 1.15, y - 0.42), (x + 0.85, y - 0.36), (x + 0.75, y - 0.22)], closed=True, fill=SKIN, width=0.9)
    for i in range(3):
        c.path([(x + 0.76 + 0.02 * i, y - 0.1 - 0.09 * i), (x + 1.02 + 0.02 * i, y - 0.13 - 0.09 * i)], width=0.7)
    c.polygon([(x + 1.4, y - 0.01), (x + 1.75, y - 0.06), (x + 1.75, y - 0.45), (x + 1.4, y - 0.42)],
              fill=tint("water", 0.6), width=0.9)


@figure("f2-10-peanut-burn", size=(w(0.75), 3.4),
        alt="The set-up for burning a peanut. An empty drinks can hangs by a wire from a stand, with a measured mass"
            " of water inside and a thermometer dipping in from the top. Below the can, a peanut is held on a bent"
            " pin stuck in a cork on a metal tray. The peanut burns with a flame that reaches up to the base of the"
            " can. An adult hand with a long lighter is shown to one side, marked adult lights the flame.")
def peanut_burn(c):
    c.path([(-1.35, 0), (-0.6, 0)], width=3.0)
    c.path([(-1.1, 0), (-1.1, 3.0), (0.2, 3.0)], width=1.6)
    c.path([(0, 3.0), (0, 2.75), (-0.3, 2.36)], width=0.8)
    c.path([(0, 2.75), (0.3, 2.36)], width=0.8)
    can(c, 0, 1.35, 0.72, 1.05)
    thermometer(c, 0.1, 1.55, 1.3)
    c.rounded_rect(-0.5, 0, 0.5, 0.07, 0.03, width=0.9, fill="light")
    c.polygon([(-0.13, 0.08), (0.13, 0.08), (0.1, 0.33), (-0.1, 0.33)], fill=CORK, width=0.9)
    c.path([(0, 0.33), (0, 0.55), (0.03, 0.6), (0.1, 0.62)], width=1.0)
    flame(c, 0, 0.66, 0.62)
    peanut(c, 0, 0.68, 0.32)
    hand(c, 0.24, 0.6)
    for y, x, words in ((2.7, 0.14, "thermometer"), (1.75, 0.3, r"water,\\measured mass")):
        c.segment((x, y), (0.55, y), color="muted", width=0.6)
        lines(c, (0.57, y), words, pos="right", align="left")
    lines(c, (1.25, 0.72), r"adult lights\\the flame", pos="above", color="accent")
    for y, x, words in ((1.95, -0.38, "can"), (0.7, -0.17, "peanut"), (0.21, -0.13, "cork")):
        c.segment((x, y), (-0.46, y), color="muted", width=0.6)
        lines(c, (-0.48, y), words, pos="left", align="right")
    c.text((0, -0.04), "metal tray", pos="below")
