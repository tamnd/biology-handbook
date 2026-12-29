"""F5, Chapter 13, fig:f5-13-two-cells (06-spots-from-two-substances.md, mechanism strip). How a leak of the inhibitor
makes a difference of the activator grow, in four steps."""

from _f5_13 import ACTIVATOR, CODE, INHIBITOR, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.55
PANELS = 4
REST = 0.42                    # the height of a bar at rest, inches
#          left: activator, inhibitor; right: activator, inhibitor (above or below rest)
STEPS = [("(a)~chance", (0.1, 0.0, -0.1, 0.0)),
         ("(b)~make", (0.22, 0.2, -0.18, -0.18)),
         ("(c)~leak", (0.22, 0.05, -0.18, -0.05)),
         ("(d)~grow", (0.42, 0.12, -0.33, -0.1))]
BASE = 1.05
WIDE, HIGH = 0.52, 1.0


def bar(c, x, height, colour, light):
    c.path([(x - 0.075, BASE), (x - 0.075, BASE + height), (x + 0.075, BASE + height), (x + 0.075, BASE)], closed=True, color=colour, width=1.0,
           fill=tint(colour, light))


@figure("f5-13-two-cells", size=(W, H), aspect="equal",
        alt="Four panels, each with two cells and in each cell two bars, one for the activator and one for the inhibitor."
            " Panel a, chance: the left activator is a little higher. Panel b, make: the left cell has more of both."
            " Panel c, leak: an arrow carries the inhibitor to the right, and its bars become nearly equal. Panel d, grow:"
            " the left activator is high and the right one low.")
def two_cells(c):
    c.view(0, W, 0, H)
    for k, (name, parts) in enumerate(STEPS):
        mid = 0.66 + 1.325 * k
        c.text((mid, 2.4), name)
        for m, (a, b) in ((-1, parts[:2]), (1, parts[2:])):
            x = mid + m * WIDE / 2
            c.path([(x - WIDE / 2, BASE - 0.08), (x + WIDE / 2, BASE - 0.08), (x + WIDE / 2, BASE + HIGH), (x - WIDE / 2, BASE + HIGH)], closed=True,
                   color="ink", width=1.0, fill="white")
            bar(c, x - 0.115, REST + a, ACTIVATOR, 0.35)
            bar(c, x + 0.115, REST + b, INHIBITOR, 0.8)
        c.segment((mid - WIDE, BASE + REST), (mid + WIDE, BASE + REST), color="ink", width=0.8, dash="dashed")
        if k == 2:
            c.spline([(mid - 0.145, BASE + 0.73), (mid + 0.05, BASE + 0.87), (mid + 0.36, BASE + 0.5)], color=INHIBITOR, width=1.4, arrow="->")
    for x, words, colour, light in ((0.55, "activator", ACTIVATOR, 0.35), (1.85, "inhibitor", INHIBITOR, 0.8)):
        c.path([(x - 0.075, 0.55), (x - 0.075, 0.75), (x + 0.075, 0.75), (x + 0.075, 0.55)], closed=True, color=colour, width=1.0, fill=tint(colour, light))
        c.text((x + 0.14, 0.65), "\\strut " + words, pos="right")
    c.segment((3.0, 0.65), (3.35, 0.65), color="ink", width=0.8, dash="dashed")
    c.text((3.41, 0.65), "\\strut level at rest", pos="right")
    c.text((W / 2, 0.25), "The wall lets the inhibitor through, and not the activator.", color="mutedtext")
