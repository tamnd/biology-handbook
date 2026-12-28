"""F2, Chapter 2, fig:energy-ladder. The energy levels of an electron as the steps of a stair, crowded near the top
and far apart near the bottom, as in a hydrogen atom. Heat lifts an electron up a step; falling back gives out one
piece of light, of a colour set by the size of the drop (bohr1913).
"""

import math

from _f2_02 import w
from bhb.figlib import figure

C = 2.6
XL, XR = 0.0, 2.9


def Y(n):
    return C * (1.0 - 1.0 / n ** 2)


@figure("f2-02-energy-ladder", size=(w(0.8), 3.0),
        alt="A ladder of horizontal lines standing for energy levels, close together near the top and far apart near"
            " the bottom. On the left an upward arrow shows an electron jumping from the lowest line to a higher one,"
            " labelled heat goes in. On the right a downward arrow shows the electron falling back, labelled light"
            " comes out, with a wavy arrow for the light. A note says a bigger drop gives bluer light.")
def energy_ladder(c):
    for n in range(1, 6):
        y = Y(n)
        c.segment((XL, y), (XR, y), color="ink", width=0.9)
        # the upper steps crowd, so their names stand apart on short leaders
        at = {3: Y(3) - 0.06, 4: Y(3) + 0.12, 5: Y(3) + 0.3}.get(n, y)
        c.segment((XR + 0.03, y), (XR + 0.16, at), color="muted", width=0.5)
        c.label((XR + 0.17, at), f"n = {n}", pos="right")
    # heat lifts the electron from n = 1 to n = 3
    c.arrow((0.95, Y(1)), (0.95, Y(3) - 0.03), color="ink", width=1.0)
    c.text((0.9, 1.0), "heat goes in", pos="left")
    c.point((0.95, Y(1)), r=2.2)
    # the electron falls back and gives out light
    c.arrow((1.5, Y(3)), (1.5, Y(1) + 0.03), color="accent", width=1.1)
    c.point((1.5, Y(3)), r=2.2, color="accent")
    # a wavy photon beside the fall
    wave = [(1.6 + 0.008 * i, 1.4 + 0.07 * math.sin(2 * math.pi * i / 25)) for i in range(101)]
    c.path(wave, color="accent", width=0.9)
    c.arrow((2.4, 1.4), (2.56, 1.4), color="accent", width=0.9)
    c.text((1.6, 1.12), "light comes out", pos="right", color="accent")
    c.text((1.5, -0.12), "a bigger drop gives bluer light", pos="below", color="muted")
