"""F3, Chapter 14, fig:radical-chain. The three stages of a radical chain drawn as a loop turned by propagation."""

import math

from _f3_14 import CODE, radical_dot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A loop of three stages. At the top, initiation: a whole molecule splits into two radicals, each with a dot,"
       " noted by heat, light or another radical, feeding into the loop. The loop is propagation: a radical meets a"
       " whole molecule and gives a product plus a new radical, and an arrow curves back to repeat, labelled runs"
       " many times, the count of radicals stays at one. Leaving the loop at the bottom, termination: two radicals"
       " meet and their dots join into a bond, labelled two radicals removed, chain ends.")


@figure("f3-14-radical-chain", size=(w(0.9), 2.9), aspect="auto", alt=ALT)
def radical_chain(c):
    cx, cy, r = 2.4, 1.5, 0.75
    # the propagation loop
    c.circle((cx, cy), r, color="muted", width=0.9)
    # arrow heads around the loop
    for a in (60, 300):
        th = math.radians(a)
        p = (cx + r * math.cos(th), cy + r * math.sin(th))
        th2 = math.radians(a - 12)
        q = (cx + r * math.cos(th2), cy + r * math.sin(th2))
        c.arrow(q, p, color="muted", width=0.9)
    c.text((cx, cy + 0.12), "propagation", pos="center", size="scriptsize", color="ink")
    c.text((cx, cy - 0.12), "runs many times", pos="center", size="scriptsize", color="mutedtext")

    # initiation at top
    c.text((cx, 2.75), "initiation", pos="center", size="scriptsize", color="ink")
    c.label((cx - 0.5, 2.45), r"\mathrm{X{:}X}", pos="center", size="scriptsize", color="ink")
    c.arrow((cx - 0.05, 2.45), (cx + 0.35, 2.45), color="ink", width=0.8)
    c.label((cx + 0.55, 2.45), r"\mathrm{X}", pos="center", size="scriptsize", color="ink")
    radical_dot(c, (cx + 0.55, 2.45), angle_deg=30, dist=0.16, color="accent")
    c.text((cx + 1.15, 2.6), "heat, light", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((cx + 0.2, 2.28), (cx + 0.1, cy + r + 0.05), color="ink", width=0.7)

    # termination at bottom
    c.arrow((cx - 0.1, cy - r - 0.05), (cx - 0.2, 0.75), color="ink", width=0.7)
    c.text((cx, 0.55), "termination: two radicals join, chain ends", pos="center", size="scriptsize", color="ink")
