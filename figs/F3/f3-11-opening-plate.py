"""F3, Chapter 11, fig:opening-plate. Aspirin hands one acetyl group to a serine of an enzyme."""

import math

from _f3_11 import CODE, double_bond, lone_pair, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Aspirin at work, drawn left to right. On the left, a molecule of aspirin is shown as a six-membered ring"
       " carrying two groups: a carboxylic acid and, above it, an acetyl ester, a short group written CH3-C with a"
       " double-bonded oxygen joined through an oxygen to the ring. A curved reaction arrow points right to an"
       " enzyme, drawn as a rounded shape with a serine side chain reaching into a pocket and ending in an O H"
       " group. A second drawing shows the result: the acetyl group now sits on the serine oxygen, the ring has"
       " left as salicylate carrying a free O H, and the pocket is blocked. A caption reads aspirin hands one"
       " acetyl group to a serine of the enzyme, and the enzyme stops.")


def hexagon(c, cx, cy, r, color="ink", width=0.9):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30)))
           for k in range(6)]
    c.polygon(pts, color=color, width=width)
    c.circle((cx, cy), r * 0.5, color=color, width=0.6)
    return pts


@figure("f3-11-opening-plate", size=(w(1), 3.1), aspect="auto", alt=ALT)
def opening_plate(c):
    yb = 2.1
    # aspirin on the left
    hexagon(c, 1.5, yb, 0.5, color="ink")
    c.text((1.5, yb - 0.95), "aspirin", pos="center", size="footnotesize", color="ink")
    c.segment((1.5, yb + 0.5), (1.5, yb + 0.95), color="ink", width=0.9)
    c.label((1.5, yb + 1.12), r"\mathrm{O{-}CO{-}CH_3}", pos="center", size="scriptsize", color="accent")
    c.text((1.5, yb + 1.42), "the acetyl ester", pos="center", size="scriptsize", color="accent")
    c.segment((1.98, yb - 0.25), (2.35, yb - 0.45), color="ink", width=0.9)
    c.label((2.72, yb - 0.6), r"\mathrm{COOH}", pos="center", size="scriptsize", color="ink")

    # reaction arrow to the enzyme
    c.spline([(3.3, yb + 0.2), (4.1, yb + 0.5), (4.9, yb + 0.2)], color="ink", width=1.0, arrow="->")

    # the enzyme with a serine in a pocket
    c.spline([(5.6, yb - 0.9), (4.9, yb), (5.6, yb + 0.95), (7.4, yb + 1.0), (8.1, yb), (7.4, yb - 0.95),
              (5.6, yb - 0.9)], color="muted", width=1.0, fill="light", closed=True)
    c.text((6.9, yb + 1.25), "the enzyme", pos="center", size="footnotesize", color="mutedtext")
    c.label((6.0, yb), r"\mathrm{Ser}", pos="center", size="scriptsize", color="ink")
    c.segment((6.3, yb), (6.75, yb), color="ink", width=0.9)
    c.label((6.95, yb), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.segment((7.12, yb), (7.45, yb + 0.28), color="accent", width=0.9)
    c.label((7.75, yb + 0.45), r"\mathrm{CO{-}CH_3}", pos="center", size="scriptsize", color="accent")
    c.text((6.9, yb - 0.75), "serine now carries the acetyl group", pos="center", size="scriptsize",
           color="accent")

    # salicylate leaving
    c.label((6.9, yb - 1.35), r"\mathrm{+\ salicylate}", pos="center", size="scriptsize", color="mutedtext")

    # caption
    c.text((4.7, 0.5), "aspirin hands one acetyl group to a serine, and the enzyme stops", pos="center",
           size="footnotesize", color="ink")
