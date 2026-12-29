"""F7, Chapter 5, fig:f7-05-hidden-enzyme. An enzyme in a closed sac, and the same enzyme when the sac is broken."""

import math

import numpy as np
from _f7_05 import CODE, inch, say  # noqa: F401
from bhb.figlib import figure, tint

S = 0.125


def enzyme(c, x, y, turn, r=0.125):
    """A round shape with a notch that fits a corner of a triangle."""
    a = np.radians(np.linspace(turn + 33, turn + 327, 30))
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a] + [(x + 0.15 * r * math.cos(math.radians(turn)), y + 0.15 * r * math.sin(math.radians(turn)))]
    c.polygon(pts, fill=tint("signal", 0.55), color="signal", width=1.0)


def triangle(c, x, y, turn, s=S):
    c.polygon([(x + s * math.cos(math.radians(turn + k)), y + s * math.sin(math.radians(turn + k))) for k in (0, 120, 240)], fill=tint("wall", 0.4), color="ink", width=0.8)


def halves(c, x, y, turn, s=S):
    """A triangle cut in two along its height, the parts moved from each other."""
    p = [np.array((math.cos(math.radians(turn + k)), math.sin(math.radians(turn + k)))) * s for k in (0, 120, 240)]
    foot = (p[1] + p[2]) / 2
    for side in (1, 2):
        away = (p[side] - foot) / np.hypot(*(p[side] - foot)) * 0.035
        c.polygon([(x + q[0] + away[0], y + q[1] + away[1]) for q in (p[0], p[side], foot)], fill=tint("wall", 0.4), color="ink", width=0.8)


@figure(
    "f7-05-hidden-enzyme",
    size=(5.29, 3.2),
    alt=(
        "Panel a: a closed sac holds six enzymes, drawn as round shapes with a notch. The triangles outside are whole. "
        "Panel b: the sac is open, enzymes have come out, and many triangles are cut in two."
    ))
def hidden(c):
    inch(c)
    y = 1.86
    # (a) the closed sac
    x = 1.25
    c.circle((x, y), 0.72, color="membrane", width=3.0, fill=tint("signal", 0.94))
    for u, v, t in ((-0.32, 0.3, 200), (0.2, 0.4, 60), (0.45, 0.02, 10), (0.12, -0.08, 130), (-0.4, -0.16, 170), (0.05, -0.47, 280)):
        enzyme(c, x + u, y + v, t)
    for u, v, t in ((-0.98, 0.95, 20), (-0.42, 1.1, 75), (0.35, 1.08, 10), (0.98, 0.9, 50), (-1.05, 0.12, 95), (1.02, -0.02, 30), (-0.95, -0.72, 5), (-0.1, -1.03, 60), (0.9, -0.82, 100)):
        triangle(c, x + u, y + v, t)
    # (b) the broken sac
    x = 4.05
    c.arc((x, y), 0.72, 52, 142, color="membrane", width=3.0)
    c.arc((x, y), 0.72, 168, 262, color="membrane", width=3.0)
    c.arc((x, y), 0.72, 290, 352, color="membrane", width=3.0)
    for u, v, t in ((-0.22, 0.2, 120), (0.1, -0.3, 285), (0.62, 0.36, 40), (1.0, 0.12, 330), (-0.93, 0.35, 160), (0.12, -0.9, 200)):
        enzyme(c, x + u, y + v, t)
    triangle(c, x + 0.62 + 0.125 * math.cos(math.radians(40)), y + 0.36 + 0.125 * math.sin(math.radians(40)), 220)
    for u, v, t in ((-0.98, 0.95, 20), (0.3, 1.05, 10), (-1.0, -0.25, 95), (0.3, 0.12, 40), (-0.33, -0.18, 150), (0.95, -0.42, 30), (-0.4, -1.0, 60)):
        halves(c, x + u, y + v, t)
    for u, v, t in ((-0.35, 1.08, 75), (-0.95, -0.8, 5), (0.8, -0.95, 100)):
        triangle(c, x + u, y + v, t)
    for x, first, second in ((1.25, "(a) closed sac:", "low activity"), (4.05, "(b) broken sac:", "high activity")):
        say(c, x, 0.42, first)
        say(c, x, 0.2, second)
