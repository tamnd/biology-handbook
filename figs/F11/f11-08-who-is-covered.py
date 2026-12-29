"""F11, Chapter 8, fig:who-is-covered. Five animals before four laws, as read on 29 December 2026
[@maestri2021; @asc2026; @awausc]."""

import math

from _f11_08 import CODE, box, hx, inch, mid, mouse, oval, w, words  # noqa: F401
from bhb.figlib import figure, tint

LAWS = [("European", "Union, 2010:", "research"), ("Great Britain,", "1986:", "research"),
        ("United", "Kingdom, 2022:", "sentience"), ("United States,", "1966: animal", "welfare")]
FUR = tint("series2", 0.6)


def trout(c, x, y):
    c.spline([(x + 0.3, y), (x + 0.12, y + 0.1), (x - 0.1, y + 0.08), (x - 0.22, y + 0.02), (x - 0.22, y - 0.02),
              (x - 0.1, y - 0.07), (x + 0.12, y - 0.09)], closed=True, color="ink", width=0.8, fill=FUR)
    c.path([(x - 0.2, y), (x - 0.32, y + 0.1), (x - 0.29, y), (x - 0.32, y - 0.1)], closed=True, color="ink", width=0.8,
           fill=FUR)
    c.path([(x - 0.02, y + 0.09), (x + 0.02, y + 0.15), (x + 0.1, y + 0.1)], closed=True, color="ink", width=0.7, fill=FUR)
    c.circle((x + 0.2, y + 0.02), 0.014, color="ink", width=0.4, fill="ink")


def octopus(c, x, y):
    for k in range(6):
        d = -0.2 + 0.08 * k
        e = 1 if d > 0 else -1
        c.spline([(x + 0.3 * d, y + 0.02), (x + d, y - 0.05), (x + 1.25 * d, y - 0.12), (x + 1.25 * d + e * 0.05, y - 0.1)],
                 color=tint("series2", 0.25), width=2.0)
    c.path(oval(x, y + 0.07, 0.105, 0.12), closed=True, color="ink", width=0.8, fill=FUR)
    for d in (-1, 1):
        c.circle((x + d * 0.045, y + 0.03), 0.014, color="ink", width=0.4, fill="ink")


def crab(c, x, y):
    for d in (-1, 1):
        for k in range(3):
            c.polyline([(x + d * 0.12, y - 0.02), (x + d * (0.24 + 0.02 * k), y + 0.05 - 0.05 * k),
                        (x + d * (0.29 - 0.01 * k), y - 0.06 - 0.045 * k)], color="ink", width=0.9)
        c.polyline([(x + d * 0.12, y + 0.04), (x + d * 0.2, y + 0.11)], color="ink", width=0.9)
        c.path(oval(x + d * 0.22, y + 0.14, 0.055, 0.035), closed=True, color="ink", width=0.7, fill=FUR)
    c.path(oval(x, y, 0.16, 0.09), closed=True, color="ink", width=0.8, fill=FUR)
    for d in (-1, 1):
        c.circle((x + d * 0.05, y + 0.1), 0.014, color="ink", width=0.4, fill="ink")


def bee(c, x, y):
    for a in (62, 108):
        r = math.radians(a)
        c.path([(x + 0.02 + 0.09 * math.cos(r) + u * math.cos(r) - v * math.sin(r),
                 y + 0.04 + 0.09 * math.sin(r) + u * math.sin(r) + v * math.cos(r)) for u, v in oval(0, 0, 0.1, 0.045)],
               closed=True, color="ink", width=0.6, fill=hx("F2F6F9"))
    c.path(oval(x - 0.03, y, 0.15, 0.08), closed=True, color="ink", width=0.8, fill=FUR)
    for k in range(3):
        c.segment((x - 0.11 + 0.07 * k, y - 0.068), (x - 0.11 + 0.07 * k, y + 0.068), color="ink", width=1.6)
    c.circle((x + 0.15, y), 0.05, color="ink", width=0.8, fill=FUR)
    c.spline([(x + 0.17, y + 0.045), (x + 0.21, y + 0.1), (x + 0.26, y + 0.1)], color="ink", width=0.6)


ROWS = [
    (lambda c, x, y: mouse(c, x + 0.02, y - 0.13, 0.78), ("a mouse bred", "for research"), (1, 1, 1, 0)),
    (trout, ("a trout",), (1, 1, 1, 0)),
    (octopus, ("an octopus",), (1, 1, 1, 0)),
    (crab, ("a crab",), (0, 0, 1, 0)),
    (bee, ("a bee",), (0, 0, 0, 0)),
]
STEP, LEFT, WIDE = 0.44, 1.61, 0.915


@figure("f11-08-who-is-covered", size=(w(1), 3.15), aspect="equal",
        alt="A table of five rows and four columns. The rows are animals, each with a small drawing: a mouse bred for "
            "research, a trout, an octopus, a crab, a bee. The columns are laws: European Union, animals in research, "
            "2010; Great Britain, animals in research, 1986; United Kingdom, sentience, 2022; United States, animal "
            "welfare, 1966. A filled square means covered and an empty square means not covered. Mouse: covered, "
            "covered, covered, not covered. Trout: covered, covered, covered, not covered. Octopus: covered, covered, "
            "covered, not covered. Crab: not covered, not covered, covered, not covered. Bee: not covered in all four.")
def who_is_covered(c):
    inch(c)
    base = 0.3
    top = base + STEP * len(ROWS)
    box(c, 0.01, top, 5.28, top + 0.6, fill=tint("ink", 0.92), width=0.8)
    for k, name in enumerate(LAWS):
        mid(c, LEFT + WIDE * (k + 0.5), top + 0.3, name)
    for i, (draw, name, marks) in enumerate(ROWS):
        y = top - STEP * (i + 0.5)
        box(c, 0.01, y - STEP / 2, 5.28, y + STEP / 2, color="muted", width=0.6)
        draw(c, 0.38, y)
        words(c, 0.74, y + 0.083 * (len(name) - 1), name)
        for k, m in enumerate(marks):
            x = LEFT + WIDE * (k + 0.5)
            box(c, x - 0.1, y - 0.1, x + 0.1, y + 0.1, fill=tint("series5", 0.15) if m else "white", width=1.0)
    for x, m, name in ((1.6, 1, "covered"), (3.2, 0, "not covered")):
        box(c, x - 0.08, 0.03, x + 0.08, 0.19, fill=tint("series5", 0.15) if m else "white", width=1.0)
        words(c, x + 0.14, 0.11, name)
