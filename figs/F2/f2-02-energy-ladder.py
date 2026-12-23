"""F2, Chapter 2, fig:energy-ladder. The energy levels of an electron as the steps of a stair, crowded near the top
and far apart near the bottom, as in a hydrogen atom. Heat lifts an electron up a step; falling back gives out one
piece of light, of a colour set by the size of the drop (bohr1913).
"""

import math

from _f2_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

C = 2.6
XL, XR = 0.6, 3.4


def Y(n):
    return C * (1.0 - 1.0 / n ** 2)


@figure("f2-02-energy-ladder", size=(w(0.8), 3.0), aspect="auto",
        alt="A ladder of horizontal lines standing for energy levels, close together near the top and far apart near"
            " the bottom. On the left an upward arrow shows an electron jumping from the lowest line to a higher one,"
            " labelled heat goes in. On the right a downward arrow shows the electron falling back, labelled light"
            " comes out, with a wavy arrow for the light. A note says a bigger drop gives bluer light.")
def energy_ladder(c):
    for n in range(1, 6):
        y = Y(n)
        c.segment((XL, y), (XR, y), color="ink", width=0.9)
        c.text((XR + 0.08, y), f"n = {n}", pos="right", size="footnotesize", math=False)
    # heat lifts the electron from n = 1 to n = 3
    c.arrow((1.2, Y(1)), (1.2, Y(3)), color="muted", width=1.0)
    c.text((1.2, (Y(1) + Y(3)) / 2), "heat", pos="left", size="footnotesize", color="mutedtext", math=False)
    c.point((1.2, Y(1)), r=2.2)
    # the electron falls back and gives out light
    c.arrow((2.6, Y(3)), (2.6, Y(1)), color="accent", width=1.1)
    c.point((2.6, Y(3)), r=2.2, color="accent")
    # a wavy photon beside the fall
    xs = [i * 0.05 for i in range(0, 17)]
    wave = [(3.0 + 0.1 * math.sin(2 * math.pi * x / 0.3), Y(1) + 0.1 + x * 2.4) for x in xs]
    c.path(wave, color="accent", width=0.9, arrow="->")
    c.text((2.0, Y(1) - 0.25), "a bigger drop gives bluer light", pos="below", size="footnotesize",
           color="mutedtext", math=False)
