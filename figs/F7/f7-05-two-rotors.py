"""F7, Chapter 5, fig:f7-05-two-rotors. Two rotors from above, to one scale, with the force at the end of a tube."""

import math

import numpy as np
from _f7_05 import CODE, GLASS, MUD, WATER, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

CM = 0.088                 # inches of paper for one centimetre of rotor
TURNS = 10000


def force(radius):
    return 1.118e-5 * radius * TURNS**2


assert round(force(5)) == 5590 and round(force(15)) == 16770


def rotor(c, x, y, tubes, inner, end, rim, wide):
    """A rotor with its tubes; all lengths are centimetres."""
    c.circle((x, y), rim * CM, fill=tint("muted", 0.8), color="ink", width=1.1)
    for k in range(tubes):
        a = 2 * math.pi * (k + 0.5) / tubes
        u = np.array((math.cos(a), math.sin(a)))
        v = np.array((-u[1], u[0]))

        def shape(lo, hi, u=u, v=v):
            pts = [lo * u + wide / 2 * v]
            for t in np.linspace(90, -90, 13):
                pts.append((hi - wide / 2 + wide / 2 * math.cos(math.radians(t))) * u + wide / 2 * math.sin(math.radians(t)) * v)
            return [(x + CM * p[0], y + CM * p[1]) for p in [*pts, lo * u - wide / 2 * v]]

        c.polygon(shape(inner, end), fill=MUD, color=None, width=0)
        back = [(x + CM * p[0], y + CM * p[1]) for p in (inner * u + wide / 2 * v, (end - 0.3 * wide) * u + wide / 2 * v, (end - 0.3 * wide) * u - wide / 2 * v, inner * u - wide / 2 * v)]
        full = shape(inner, end)
        c.polygon([back[0], back[1], back[2], back[3]], fill=WATER, color=None, width=0)
        c.polygon(full, color=GLASS, width=0.9)
    c.circle((x, y), end * CM, color="series2", width=0.9, dash="dashed")
    c.circle((x, y), 0.055, fill="ink", color=None)


@figure(
    "f7-05-two-rotors",
    size=(5.29, 3.55),
    alt=(
        "Two rotors seen from above, drawn to one scale, both at 10,000 turns per minute. The small one has six tubes "
        "that end 5 centimetres from the axis, and 5,590 times gravity. The large one has eight tubes that end 15 "
        "centimetres from the axis, and 16,770 times gravity."
    ))
def rotors(c):
    inch(c)
    y = 1.9
    a, b = 0.95, 3.72
    rotor(c, a, y, 6, 1.9, 5, 6, 1.35)
    rotor(c, b, y, 8, 6.4, 15, 16.6, 2.5)
    c.arrow((b, y), (b + 15 * CM, y), color="series2", width=1.3)
    say(c, b + 0.33, y + 0.125, "15 cm", color="series2")
    low = y - 6 * CM - 0.14
    c.arrow((a, low), (a + 5 * CM, low), color="series2", width=1.3)
    c.segment((a, y - 0.06), (a, low - 0.05), color="series2", width=0.7)
    c.segment((a + 5 * CM, y - 0.02), (a + 5 * CM, low - 0.05), color="series2", width=0.7, dash="dashed")
    say(c, a - 0.05, low, "5 cm", pos="left", color="series2", gap=0)
    lines(c, (a, 3.05), "both: 10,000 turns|per minute")
    say(c, a, 0.72, "5,590 times gravity")
    say(c, b, 0.2, "16,770 times gravity")
    c.segment((a - 5 * CM, 0.33), (a + 5 * CM, 0.33), width=1.4)
    for s in (-5, 5):
        c.segment((a + s * CM, 0.29), (a + s * CM, 0.37), width=1.2)
    say(c, a, 0.19, "10 cm")
