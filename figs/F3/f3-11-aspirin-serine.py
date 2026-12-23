"""F3, Chapter 11, fig:aspirin-serine. Aspirin hands its acetyl group to a serine."""

import math

from _f3_11 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn left to right. On the left, aspirin: a six-membered ring carrying a carboxylic acid group"
       " and, above it, an acetyl ester drawn as CH3-C double bond O joined through an oxygen to the ring. An"
       " enzyme serine reaches in from below with an O H group whose oxygen lone pair has a curved arrow to the"
       " acetyl carbonyl carbon. A reaction arrow points right. On the right: the acetyl group now joined to the"
       " serine oxygen as an ester, CH3-CO-O-serine, and salicylate leaving as the ring carrying a free O H and"
       " its carboxylate. The active site is marked blocked. A note reads aspirin hands its acetyl group to the"
       " serine; salicylate leaves and the enzyme is stopped.")


def hexagon(c, cx, cy, r, color="ink", width=0.9):
    pts = [(cx + r * math.cos(math.radians(60 * k + 30)), cy + r * math.sin(math.radians(60 * k + 30)))
           for k in range(6)]
    c.polygon(pts, color=color, width=width)
    c.circle((cx, cy), r * 0.5, color=color, width=0.6)


@figure("f3-11-aspirin-serine", size=(w(1), 3.1), aspect="auto", alt=ALT)
def aspirin_serine(c):
    # aspirin on the left
    cx, cy = 1.3, 2.1
    hexagon(c, cx, cy, 0.42, color="ink")
    c.segment((cx + 0.36, cy - 0.21), (cx + 0.7, cy - 0.4), color="ink", width=0.9)
    c.label((cx + 0.95, cy - 0.5), r"\mathrm{COOH}", pos="center", size="scriptsize", color="ink")
    # the acetyl ester above the ring
    c.segment((cx, cy + 0.42), (cx, cy + 0.72), color="ink", width=0.9)
    c.label((cx, cy + 0.88), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.segment((cx + 0.12, cy + 0.95), (cx + 0.4, cy + 1.08), color="accent", width=0.9)
    carbonyl(c, (cx + 0.55, cy + 1.14), up=0.4, color="accent", o_size="scriptsize")
    c.label((cx + 1.0, cy + 1.14), r"\mathrm{CH_3}", pos="center", size="scriptsize", color="accent")
    c.text((cx + 0.3, cy + 1.6), "the acetyl ester", pos="center", size="scriptsize", color="accent")
    # serine reaching from below
    c.label((cx + 0.2, cy - 1.2), r"\mathrm{Ser{-}OH}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (cx + 0.55, cy - 1.02), 90, dist=0.1, color="accent")
    push(c, (cx + 0.55, cy - 0.9), (cx + 0.55, cy + 0.6), (cx + 0.55, cy + 1.0), color="accent")
    c.text((cx, cy - 1.55), "aspirin", pos="center", size="footnotesize", color="ink")

    # reaction arrow
    c.arrow((3.4, cy), (4.3, cy), color="ink", width=0.9)

    # product on the right
    x = 5.2
    c.label((x, cy), r"\mathrm{Ser{-}O{-}CO{-}CH_3}", pos="center", size="scriptsize", color="accent")
    c.text((x, cy - 0.4), "serine now acylated", pos="center", size="scriptsize", color="accent")
    c.text((x, cy - 0.75), "active site blocked", pos="center", size="scriptsize", color="mutedtext")
    # salicylate leaving
    sx, sy = x, cy + 1.0
    hexagon(c, sx, sy, 0.3, color="muted")
    c.label((sx + 0.55, sy), r"+\ \mathrm{salicylate}", pos="center", size="scriptsize", color="mutedtext")

    c.text((4.3, 0.5), "aspirin hands its acetyl group to the serine; salicylate leaves and the enzyme is stopped",
           pos="center", size="footnotesize", color="ink")
