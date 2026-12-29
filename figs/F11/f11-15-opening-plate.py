"""F11, Chapter 15, fig:opening-plate. A worry leaves the room: a made-up desk of an eye doctor at 17:43 and a message
that goes to a group of former classmates."""

import math

from _f11_15 import CODE, DARK, GREY, TOP, WOOD, box, mid, page, phone, w  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure


def eye_chart(c, x, y):
    """A chart for eye tests: rows of open squares that get smaller from row to row. y is the top."""
    box(c, x - 0.42, y - 1.2, x + 0.42, y, fill="white", width=1.1)
    turn = [0, 1, 2, 3, 1, 0, 3, 2, 2, 1, 3, 0, 1, 2, 0]
    k, yy = 0, y - 0.2
    for n, s in ((1, 0.2), (2, 0.145), (3, 0.105), (4, 0.075), (5, 0.052)):
        for i in range(n):
            xx = x + (i - (n - 1) / 2) * s * 1.85
            a = turn[k] * math.pi / 2
            k += 1
            sides = [((-0.5, -0.5), (-0.5, 0.5))] + [((-0.5, t), (0.5, t)) for t in (-0.42, 0, 0.42)]
            for p, q in sides:
                pts = [(xx + s * (u * math.cos(a) - v * math.sin(a)), yy + s * (u * math.sin(a) + v * math.cos(a)))
                       for u, v in (p, q)]
                c.segment(*pts, color="ink", width=max(0.7, 11 * s))
        yy -= s * 0.95 + 0.095


def clock(c, x, y, r=0.3):
    c.circle((x, y), r, color="ink", width=1.4, fill="white")
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((x + 0.86 * r * math.sin(a), y + 0.86 * r * math.cos(a)),
                  (x + 0.96 * r * math.sin(a), y + 0.96 * r * math.cos(a)), color="ink", width=1.0)
    for turn, size, width in ((17 + 43 / 60) * 30, 0.5, 2.0), (43 * 6, 0.78, 1.3):
        a = math.radians(turn)
        c.segment((x, y), (x + size * r * math.sin(a), y + size * r * math.cos(a)), color="ink", width=width)
    c.circle((x, y), 0.02, color="ink", width=0.5, fill="ink")


@figure("f11-15-opening-plate", size=(w(1), 2.95), aspect="equal",
        alt="A desk in a room for eye tests with a chart of signs that get smaller, a clock at seventeen "
            "minutes to six, a sheet with a printed result, a pen, a mug and a phone with grey lines. From "
            "the phone a thin line runs right and splits to nine small phones in three rows. Nobody is there.")
def opening_plate(c):
    box(c, 0.02, 0.62, 3.2, 2.93, fill=hx("F4F6F8"), color="light", width=0.6)
    eye_chart(c, 0.62, 2.78)
    clock(c, 1.62, 2.4)
    mid(c, 1.62, 1.93, "17:43")
    for x in (0.2, 2.86):                                                  # the desk
        box(c, x, 0.05, x + 0.14, 0.72, fill=WOOD)
    c.path([(0.05, 0.86), (3.15, 0.86), (3.0, 1.2), (0.2, 1.2)], closed=True, color="ink", width=1.0, fill=TOP)
    box(c, 0.05, 0.7, 3.15, 0.86, fill=WOOD)
    c.path([(0.55, 0.92), (1.2, 0.92), (1.28, 1.14), (0.7, 1.14)], closed=True, color="ink", width=0.8, fill="white")
    for k in range(4):
        yy = 0.965 + 0.045 * k
        c.segment((0.66 + 0.6 * (yy - 0.92), yy), (1.12 + 0.35 * (yy - 0.92), yy), color="muted", width=0.7)
    c.segment((1.4, 0.93), (1.62, 1.1), color="ink", width=2.0)              # the pen
    c.path([(2.9, 1.0), (2.68, 1.0), (2.66, 1.3), (2.92, 1.3)], closed=True, color="ink", width=1.0, fill=GREY)
    c.path([(2.66, 1.24), (2.56, 1.22), (2.56, 1.08), (2.67, 1.06)], color="ink", width=1.4)
    node, rows, cols = 3.42, (2.3, 1.45, 0.6), (3.95, 4.5, 5.05)
    c.segment((2.3, 1.45), (node, 1.45), color="ink", width=0.9)
    c.segment((node, rows[2]), (node, rows[0]), color="ink", width=0.9)
    for y in rows:
        c.segment((node, y), (cols[-1], y), color="ink", width=0.9)
    phone(c, 2.18, 1.45, 0.82, 4)                                           # the phone stands on a small foot
    c.path([(2.0, 1.02), (2.36, 1.02), (2.3, 1.09), (2.06, 1.09)], closed=True, color="ink", width=0.8, fill=DARK)
    for y in rows:
        for x in cols:
            phone(c, x, y, 0.46, 3)
    mid(c, 4.5, 2.8, "former classmates")
