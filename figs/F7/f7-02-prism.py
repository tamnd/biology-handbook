"""F7, Chapter 2, fig:f7-02-prism. The test with the prism: with it, and in the dark without it (seen from above).

The bent rays follow the law of refraction for a prism of 27 degrees 15 minutes, first face square to the ray."""

import math

from _f7_02 import CODE, PALE, SHADE, inch, lines, say  # noqa: F401
from bhb.figlib import figure

APEX = math.radians(27.25)
INDEX = (1.04, 1.32, 1.6, 1.85)  # from the smallest to the largest that Blondlot gave, two made up between them
BEND = [math.asin(n * math.sin(APEX)) - APEX for n in INDEX]
RAIL = 1.28  # from the prism to the sliding line


@figure(
    "f7-02-prism",
    size=(5.29, 2.7),
    alt=(
        "Two panels seen from above. Panel a: a lamp, a slit, a prism and a bent ray that meets a sliding line of "
        "glowing paint, with four marked places. Panel b: the prism is gone, its place a dashed outline, and the "
        "same four places are marked."
    ))
def prism(c):
    inch(c)
    for k in (0, 1):
        x0 = 2.74 * k
        c.rounded_rect(x0, 0, x0 + 2.5, 1.9, 0.05, fill=PALE, color="muted", width=0.7)
        y = 1.42
        c.rounded_rect(x0 + 0.1, y - 0.17, x0 + 0.44, y + 0.17, 0.03, fill="white", color="ink", width=0.9)
        c.circle((x0 + 0.27, y), 0.07, fill="#F3C36B", color="ink", width=0.7)
        say(c, x0 + 0.27, y + 0.29, "lamp")
        c.rounded_rect(x0 + 0.6, y + 0.03, x0 + 0.65, y + 0.24, 0.005, fill="ink", color=None)
        c.rounded_rect(x0 + 0.6, y - 0.24, x0 + 0.65, y - 0.03, 0.005, fill="ink", color=None)
        say(c, x0 + 0.62, y - 0.36, "slit")
        xp = x0 + 0.98
        # the prism: the thin edge above, the ray bends towards the thick side below
        h = 0.5
        out = xp + (h / 2 + 0.0) * math.tan(APEX)
        shape = [(xp, y + h / 2), (xp, y - h / 2), (xp + h * math.tan(APEX), y - h / 2)]
        rail = out + RAIL
        if k == 0:
            c.polygon(shape, fill=SHADE, color="ink", width=1.0)
            c.segment((x0 + 0.44, y), (out, y), color="series1", width=1.1)
            for b in BEND:
                c.segment((out, y), (rail, y - RAIL * math.tan(b)), color="series1", width=0.9, dash="dashed")
            say(c, xp + 0.12, y - 0.4, "prism")
        else:
            c.polygon(shape, color="muted", width=1.0, dash="dashed")
            c.segment((x0 + 0.44, y), (rail - 0.04, y), color="muted", width=0.8, dash="dotted")
            say(c, xp + 0.12, y - 0.4, "gone", color="series2")
        c.segment((rail, 0.42), (rail, 1.72), color="ink", width=1.0)
        for b in BEND:
            yy = y - RAIL * math.tan(b)
            c.circle((rail, yy), 0.042, fill="series2", color="ink", width=0.6)
        lines(c, (x0 + 1.05, 0.38), "places where the line|seems to brighten")
        c.arrow((x0 + 1.77, 0.45), (rail - 0.07, y - RAIL * math.tan(BEND[-1]) - 0.02), color="muted", width=0.8)
        say(c, x0 + 1.25, -0.17, ("(a)~with the prism", "(b)~the same, prism taken away")[k])
