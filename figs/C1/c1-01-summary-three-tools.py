"""C1, Chapter 1, fig:summary-three-tools. The three tools of the chapter side by side: the eye, the light microscope

and the electron microscope, each with the smallest gap it tells apart and one thing it shows, on a ladder of lengths.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e-4, 1e3                      # the ends of the bottom ladder, in micrometres (0.1 nm and 1 mm)
EYE, LIGHT, ELECTRON = 1e2, 0.2, 2e-4   # the limits: 0.1 mm, 0.2 µm (abbe1873), 0.2 nm (ruska1987)
assert LIGHT == 0.2 and ELECTRON == 0.2 / 1000 and EYE == 0.1 * 1000
COLS = [(19, EYE, "the eye", "0.1 mm apart", "a frog egg"),
        (50, LIGHT, "light microscope", "0.2 µm apart", "a cell and its nucleus"),
        (85, ELECTRON, "electron microscope", "0.2 nm apart", "a ribosome and a membrane")]


def xf(um):
    return 8 + ((math.log10(HI) - math.log10(um)) / (math.log10(HI) - math.log10(LO))) * 80


def eye_icon(c, x, y):
    c.arc((x, y - 2.2), 3.2, 40, 140, color="ink", width=1.0)
    c.arc((x, y + 2.2), 3.2, 220, 320, color="ink", width=1.0)
    c.circle((x, y), 1.0, color="ink", width=1.0)


def lens_icon(c, x, y):
    for dy in (1.4, -1.4):
        c.polygon([(x + 3 * math.cos(math.radians(a)), y + dy + 0.9 * math.sin(math.radians(a)))
                   for a in range(0, 360, 20)], color="ink", width=0.9)


def beam_icon(c, x, y):
    c.polyline([(x, y + 3), (x - 1.4, y + 1), (x + 1.4, y - 1), (x, y - 3)], color="ink", width=1.0)
    c.path([(x, y - 3), (x, y - 4)], color="ink", width=1.0, arrow="->")


@figure("c1-01-summary-three-tools", size=(w(0.95), 3.0), aspect="auto",
        alt="Three columns: the eye, the light microscope and the electron microscope. Under each is the smallest gap"
            " it can tell apart (0.1 millimetre, 0.2 micrometre, 0.2 nanometre) and one thing it shows (a frog egg; a"
            " cell and its nucleus; a ribosome and a membrane). A horizontal ladder of lengths at the bottom joins the"
            " three limits, with the electron limit at the size of atoms marked in the accent colour.")
def summary_three_tools(c):
    icons = {19: eye_icon, 50: lens_icon, 85: beam_icon}
    for x, limit, name, gap, shows in COLS:
        acc = limit == ELECTRON
        col = "accent" if acc else "ink"
        c.text((x, 92), name, pos="center", size="footnotesize")
        icons[x](c, x, 82)
        c.text((x, 70), gap, pos="center", size="footnotesize", color=col)
        c.text((x, 62), "tells apart", pos="center", size="footnotesize", color="mutedtext")
        c.text((x, 50), shows, pos="center", size="footnotesize")
        c.text((x, 42), "shows", pos="center", size="footnotesize", color="mutedtext")
        # the leader down to the limit tick on the ladder
        lx = xf(limit)
        c.polyline([(x, 36), (lx, 20), (lx, 14)], color="muted", width=0.5)
        c.point((lx, 12), color=col, r=2.0 if acc else 1.6)

    # the ladder of lengths at the bottom
    c.segment((xf(HI), 12), (xf(LO), 12), color="ink", width=1.2)
    for e in range(3, -5, -1):
        v = 10.0 ** e
        x = xf(v)
        c.tick((x, 12), (0, -1), length=3.0)
        name = {3: "1 mm", 0: "1 µm", -3: "1 nm"}.get(e, "")
        if name:
            c.text((x, 8.5), name, pos="below", size="footnotesize", color="mutedtext")
    c.text((xf(LO) - 1, 12), "smaller", pos="right", size="footnotesize", color="mutedtext")
