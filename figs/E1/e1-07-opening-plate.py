"""E1, Chapter 7, fig:e1-07-opening-plate. A beach with northern elephant seals, and over it two rows of bars for one
stretch of the DNA of ten animals. The bars are made up."""

import math

from _e1_07 import CODE, DOTTED, FULL, HOLLOW, STRIPED, bent, seal, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

THEN = [FULL, STRIPED, FULL, HOLLOW, DOTTED, FULL, HOLLOW, STRIPED, HOLLOW, FULL]
NOW = [FULL, FULL, FULL, FULL, HOLLOW, FULL, FULL, FULL, FULL, FULL]
SIZE = (w(1), 3.5)


def bar(c, x, y, kind, wide=0.24, high=0.3):
    pts = [(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)]
    c.polygon(pts, fill="accent" if kind == FULL else "white", color="ink", width=0.7)
    if kind == STRIPED:
        for k in (1, 2, 3):
            c.segment((x, y + high * k / 4), (x + wide, y + high * k / 4), color="ink", width=0.7)
    if kind == DOTTED:
        for k in (1, 2, 3):
            c.circle((x + wide / 2, y + high * k / 4), 0.028, fill="ink", color=None)


@figure("e1-07-opening-plate", size=SIZE, aspect="equal",
        alt="A drawing of a beach with the sea behind it. A large male northern elephant seal with a hanging nose raises"
            " its head on the left. Beside it lie several smaller females and two dark pups. Above the seals, two rows"
            " of small bars stand for one stretch of the DNA of ten animals. In the upper row, marked before 1892, the"
            " bars have four different fillings. In the lower row, marked today, all ten bars have the same filling"
            " except one.")
def opening_plate(c):
    wid, _ = sheet(c, *SIZE)
    for y, name, row in ((3.02, "before 1892", THEN), (2.56, "today", NOW)):
        words(c, 0.95, y + 0.15, name, pos="left")
        for k, kind in enumerate(row):
            bar(c, 1.15 + 0.39 * k, y, kind)
    c.polygon([(0, 1.3), (wid, 1.3), (wid, 2.16), (0, 2.16)], fill=tint("ink", 0.88), color=None)
    c.segment((0, 2.16), (wid, 2.16), color="muted", width=0.8)
    for y, x0, x1 in ((2.05, 2.0, 2.7), (1.96, 3.7, 4.6), (1.87, 1.8, 2.5), (1.84, 4.4, 5.0), (1.98, 0.02, 0.3),
                      (1.8, 3.0, 3.7)):
        c.path([(x0 + (x1 - x0) * k / 20, y + 0.018 * math.sin(k * math.pi / 2.5)) for k in range(21)], color="muted",
               width=0.7)
    shore = [(wid * k / 40, 1.52 + 0.05 * math.sin(k * 0.45) + 0.02 * math.sin(k * 1.3)) for k in range(41)]
    c.polygon([(0, 0), *shore, (wid, 0)], fill=tint("ink", 0.96), color=None)
    c.path(shore, color="muted", width=0.9)
    for x, y in ((0.3, 0.12), (1.5, 0.1), (2.4, 0.42), (3.3, 0.06), (4.9, 0.14), (2.0, 1.3), (4.95, 1.25), (0.1, 0.4),
                 (4.2, 0.08), (1.95, 0.22), (2.35, 0.08)):
        c.circle((x, y), 0.012, fill="muted", color=None)
    seal(c, 3.1, 1.02, 0.78, fill=tint("ink", 0.7))
    seal(c, 4.95, 0.78, 0.8, fill=tint("ink", 0.78), facing=-1)
    seal(c, 0.26, 0.42, 0.96, male=True, fill=tint("ink", 0.6))
    seal(c, 2.24, 0.93, 0.42, fill=tint("ink", 0.2))
    seal(c, 3.38, 0.2, 0.9, fill=tint("ink", 0.74))
    seal(c, 2.55, 0.1, 0.42, fill=tint("ink", 0.2))
