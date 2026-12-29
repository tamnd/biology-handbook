"""E4, Chapter 6, fig:e4-06-tilted-magnets (01-stones-that-ice-carried.md). The tilt of a magnet needle and the latitude.

The field is that of a bar magnet along the axis: tan(tilt) = 2 tan(latitude). The point is the Elatina Formation, tilt 14.7
degrees, latitude about 7.5 degrees, after Sohl, Christie-Blick and Kent (1999)."""

import numpy as np

from _e4_06 import CLEAR, CODE, lead, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.95


@figure("e4-06-tilted-magnets", size=(W, H), aspect="equal",
        alt="Left, half of a globe with needles of a compass that can also tip up and down, set at five places from the equator to the pole. At the equator the needle lies level with the"
            " ground, at 30 degrees it dips by 49 degrees, and at the pole it stands upright. Right, a curve of the tilt against the latitude, from 0 at the equator to 90 at the pole; a"
            " dot near its foot marks the Elatina rock, with a tilt of 14.7 and a latitude of 7.5 degrees.")
def magnets(c):
    c.view(0, W, 0, H)
    x, y, r = 0.28, 1.42, 1.02
    t = np.radians(np.linspace(-90, 90, 90))
    c.polygon(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), fill=CLEAR, color=None)
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), color="ink", width=1.0)
    c.segment((x, y - r - 0.16), (x, y + r + 0.16), color="muted", width=0.8, dash="dashed")
    c.segment((x, y), (x + r, y), color="muted", width=0.6)
    for lat, words in ((0, "equator, tilt $0^\\circ$"), (30, "$30^\\circ$, tilt $49^\\circ$"), (60, "$60^\\circ$, tilt $74^\\circ$"), (90, "pole, tilt $90^\\circ$")):
        a = np.radians(lat)
        tilt = np.arctan2(2 * np.sin(a), np.cos(a))
        north, down = np.array([-np.sin(a), np.cos(a)]), np.array([-np.cos(a), -np.sin(a)])
        d = np.cos(tilt) * north + np.sin(tilt) * down
        p = np.array([x, y]) + r * np.array([np.cos(a), np.sin(a)])
        c.arrow(tuple(p - 0.17 * d), tuple(p + 0.17 * d), color="ink", width=1.8)
        c.circle(tuple(p), 0.03, fill="ink", color=None, n=20)
        q = {0: (x + r + 0.12, y - 0.04), 30: (x + 1.18, y + 0.5), 60: (x + 0.82, y + 0.99), 90: (x + 0.14, y + r + 0.17)}[lat]
        say(c, *q, words, pos="right")
    say(c, 0.95, 0.12, "(a)~needles")
    f = ph.Frame(c, (0, 90), (0, 90), box=(3.2, 0.7, 5.1, 2.55))
    f.axes("", "", over=0.08, xticks=[0, 30, 60, 90], yticks=[0, 30, 60, 90])
    f.curve(lambda v: np.degrees(np.arctan(2 * np.tan(np.radians(min(v, 89.9999))))), color="ink", width=1.6)
    say(c, 4.15, 0.4, "latitude (degrees)")
    say(c, 2.95, 2.78, "tilt (degrees)", pos="right")
    p = f(7.5, 14.7)
    c.circle(tuple(p), 0.045, fill="accent", color=None, n=30)
    say(c, p[0] + 0.5, p[1] + 0.02, "Elatina rock", pos="right")
    lead(c, (p[0] + 0.46, p[1] + 0.03), (p[0] + 0.09, p[1] + 0.005))
    say(c, 4.15, 0.12, "(b)~tilt and latitude")
