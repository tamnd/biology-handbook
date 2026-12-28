"""C1, Chapter 1, fig:summary-three-tools. The three tools of the chapter side by side: the eye, the light microscope

and the electron microscope, each with the smallest gap it tells apart and one thing it shows, on a ladder of lengths.
"""

import math

from _c1_kit import Part, inches
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e-4, 1e3                      # the ends of the bottom ladder, in micrometres (0.1 nm and 1 mm)
EYE, LIGHT, ELECTRON = 1e2, 0.2, 2e-4   # the limits: 0.1 mm, 0.2 µm (abbe1873), 0.2 nm (ruska1987)
assert LIGHT == 0.2 and ELECTRON == 0.2 / 1000 and EYE == 0.1 * 1000
COLS = [(0.75, EYE, "the eye", "0.1 mm", "a frog egg"),
        (2.4, LIGHT, "light microscope", "0.2 µm", "a cell and its nucleus"),
        (4.05, ELECTRON, "electron microscope", "0.2 nm", "a ribosome and a membrane")]


def xf(um):
    return 0.2 + ((math.log10(HI) - math.log10(um)) / (math.log10(HI) - math.log10(LO))) * 4.2


def eye_icon(c):
    c.spline([(-3.2, 0), (-1.6, 1.3), (0, 1.75), (1.6, 1.3), (3.2, 0)], color="ink", width=1.0)
    c.spline([(-3.2, 0), (-1.6, -1.3), (0, -1.75), (1.6, -1.3), (3.2, 0)], color="ink", width=1.0)
    c.circle((0, 0), 1.0, color="ink", width=1.0)


def lens_icon(c):
    for dy in (1.4, -1.4):
        c.polygon([(3 * math.cos(math.radians(a)), dy + 0.9 * math.sin(math.radians(a)))
                   for a in range(0, 360, 20)], color="ink", width=0.9)


def beam_icon(c):
    c.path([(0.6, 3), (-0.9, 0.2), (0.9, 0.6), (-0.6, -3)], color="ink", width=1.0, arrow="->")


@figure("c1-01-summary-three-tools", size=(w(0.95), 2.45), alt="Three columns: the naked eye, the light microscope and the electron microscope. Under each, the"
            " smallest distance it can tell apart: 0.1 millimetre; 0.2 micrometres; 0.2 nanometres. Under each,"
            " one thing from the chapter it can show: the eye a frog egg; the light microscope a cell and its"
            " nucleus; the electron microscope a ribosome and a membrane. A ladder of lengths below carries a mark"
            " at each of the three distances.")
def summary_three_tools(c):
    inches(c, w(0.95), 2.45)
    icons = (eye_icon, lens_icon, beam_icon)
    for (x, limit, name, gap, shows), icon in zip(COLS, icons, strict=True):
        acc = limit == ELECTRON
        col = "accent" if acc else "ink"
        c.text((x, 2.2), name)
        icon(Part(c, (x, 1.93), 0.045))
        c.text((x, 1.62), "tells apart", color="mutedtext")
        c.text((x, 1.46), gap, color=col)
        c.text((x, 1.18), "shows", color="mutedtext")
        c.text((x, 1.02), shows)
        lx = xf(limit)                    # the leader down to the limit on the ladder
        c.polyline([(x, 0.88), (lx, 0.7), (lx, 0.42)], color="muted", width=0.5)
        c.point((lx, 0.35), color=col, r=2.0 if acc else 1.6)
    # the ladder of lengths at the bottom
    c.path([(xf(HI), 0.35), (xf(LO) + 0.15, 0.35)], color="ink", width=1.2, arrow="->")
    for e in range(3, -5, -1):
        x = xf(10.0 ** e)
        c.tick((x, 0.35), (0, -1), length=3.0)
        name = {3: "1 mm", 0: "1 µm", -3: "1 nm"}.get(e, "")
        if name:
            c.text((x, 0.3), name, pos="below", color="mutedtext")
    c.text((xf(LO) + 0.17, 0.3), "smaller", pos="below", color="mutedtext")
