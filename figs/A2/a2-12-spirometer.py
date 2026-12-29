"""A2, Chapter 12, fig:a2-12-spirometer. The spirometer in principle, and a trace drawn from the values of the reference woman."""

import numpy as np

from _a2_12 import AIR, FAINT, GREY, PALE, SOFT, WATER, breath, inch, line, rect, say, w
from bhb.figlib import figure, tint

ALT = ("Panel a: a drum of a spirometer upside down in water with a tube to a mouth and a pen on a paper strip. Panel b: a trace of volume over time for the reference woman. "
       "Four quiet waves between 2.70 and 3.16 litres, then a rise to 5.0 litres, a fall to 1.4 litres, and quiet waves again. Brackets at the right mark the quiet breath, the reserve in, the reserve out and the air that stays.")
W, H = w(1), 3.10
REST, QUIET, FULL, STAY = 2.70, 0.46, 5.0, 1.4


def trace():
    """Time in units of one quiet breath, and litres."""
    out = []
    for u in np.linspace(0, 4, 400):
        out.append((u, REST + QUIET * breath(u)))
    up = lambda a, b, s: a + (b - a) * 0.5 * (1 - np.cos(np.pi * s))
    for t0, long, a, b in ((4.0, 0.9, REST, FULL), (4.9, 0.25, FULL, FULL), (5.15, 1.6, FULL, STAY), (6.75, 0.3, STAY, STAY), (7.05, 0.7, STAY, REST + QUIET), (7.75, 0.5, REST + QUIET, REST)):
        out += [(t0 + long * s, up(a, b, s)) for s in np.linspace(0, 1, 80)]
    out += [(8.3 + u, REST + QUIET * breath(u)) for u in np.linspace(0, 1.95, 200)]
    return out


def machine(c):
    floor, top = 0.42, 1.10
    # the tub with its water
    rect(c, 0.14, floor, 1.10, top, fill="white", width=1.4)
    rect(c, 0.15, floor + 0.01, 1.09, top - 0.12, fill=WATER, color=None)
    # the drum, upside down, with air in it
    x0, x1, d0, d1 = 0.27, 0.97, 0.66, 1.62
    rect(c, x0, 0.86, x1, d1, fill=AIR, color=None)
    c.path([(x0, d0), (x0, d1), (x1, d1), (x1, d0)], width=2.0)
    c.path([(x0 + 0.02, 0.86), (x1 - 0.02, 0.86)], width=0.7)
    # the tube from the mouth, through the water into the air of the drum
    tube = [(0.62, 1.20), (0.62, 0.54), (1.18, 0.54), (1.30, 0.70), (1.30, 1.06), (1.42, 1.20), (1.55, 1.20)]
    from bhb.figlib.bio import shape as sh
    pts = np.vstack([[tube[0]], sh.spline([tube[1], (0.90, 0.53), tube[2], tube[3], tube[4], tube[5], tube[6]], 8)])
    c.path(pts, width=5.2)
    c.path(np.vstack([[(0.62, 1.215)], pts[1:], [(1.565, 1.20)]]), color="white", width=3.4)
    # the cord over two wheels, with the weight that carries the pen
    y = 2.36
    c.path([(0.62, d1), (0.62, y)], width=0.9)
    c.path([(0.62 + 0.08, y + 0.08), (1.38, y + 0.08)], width=0.9)
    c.path([(1.46, y), (1.46, 1.94)], width=0.9)
    for x in (0.70, 1.38):
        c.circle((x, y), 0.08, fill=PALE, color="ink", width=0.9)
        c.circle((x, y), 0.015, fill="ink", color=None)
    rect(c, 1.38, 1.72, 1.54, 1.94, fill=GREY, width=0.9)
    c.path([(1.54, 1.83), (1.68, 1.83)], width=1.4)
    # the paper strip
    rect(c, 1.68, 1.50, 1.96, 2.22, fill="white", width=0.8)
    c.path([(1.68 + 0.052 * k, 1.83 + 0.05 * np.sin(1.3 * k) * (1 if k < 3.9 else 1)) for k in np.linspace(0, 5.3, 60)], color="accent", width=1.4)
    say(c, 0.62, 1.43, "air", gap=0)
    say(c, 1.60, 1.02, "mouth")
    say(c, 0.62, 0.28, "water")
    say(c, 1.72, 2.36, "pen")
    c.arrow((0.14, 1.30), (0.14, 1.62), width=1.3, color="accent")


@figure("a2-12-spirometer", size=(W, H), alt=ALT)
def spirometer(c):
    inch(c, W, H)
    machine(c)
    say(c, 0.92, 0.07, "(a)~the machine")
    x0, x1, y0, y1 = 2.44, 4.24, 0.42, 2.72
    lit = lambda v: y0 + (y1 - y0) * v / 5.0
    rect(c, x0, y0, x1, lit(STAY), fill=PALE, color=None)
    c.arrow((x0, y0), (x0, y1 + 0.18), width=0.8)
    c.arrow((x0, y0), (x1 + 0.08, y0), width=0.8)
    for v in range(6):
        c.segment((x0, lit(v)), (x0 - 0.04, lit(v)), width=0.7)
        c.label((x0 - 0.05, lit(v)), str(v), pos="left", tick=True)
    say(c, x0 - 0.18, y1 + 0.27, "litres in the lung", pos="right", gap=0)
    pts = trace()
    long = pts[-1][0]
    c.path([(x0 + (x1 - x0) * t / long, lit(v)) for t, v in pts], color="accent", width=1.7)
    levels = (0, STAY, REST, REST + QUIET, FULL)
    for v in levels[1:]:
        c.path([(x0, lit(v)), (4.36, lit(v))], color="mutedtext", width=0.6, dash="dashed")
    for a, b, name in ((0, STAY, "stays"), (STAY, REST, "reserve out"), (REST, REST + QUIET, "quiet"), (REST + QUIET, FULL, "reserve in")):
        c.path([(4.32, lit(a) + 0.012), (4.32, lit(b) - 0.012)], width=0.9, arrow="<->" if b - a > 1 else None)
        say(c, 4.39, lit((a + b) / 2), name, pos="right", gap=0)
    say(c, (x0 + x1) / 2, 0.29, "time")
    say(c, (x0 + x1) / 2 + 0.3, 0.07, "(b)~the reference woman")
