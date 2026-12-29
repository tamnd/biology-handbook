"""F11, Chapter 11, fig:opening-plate. The desk of somebody who takes pictures. A drawing and not a real room."""

from _f11_11 import CODE, box, camera, hx, mid, tint, w  # noqa: F401
from _f11_table import chair
from bhb.figlib import figure

WOOD, EDGE = hx("F3ECDF"), hx("E3D8C6")


def line_at(x):
    """The height of the line that hangs from two nails."""
    return 2.92 + 0.045 * (x - 2.1) ** 2


@figure("f11-11-opening-plate", size=(w(1), 3.15), aspect="equal",
        alt="A desk seen from the front. On it stand a camera and a lamp. Above it three prints hang from a line to "
            "dry, with plain grey shapes. On the wall a calendar sheet reads August 1978. The chair is empty.")
def opening_plate(c):
    c.segment((0.0, 0.08), (5.28, 0.08), color="muted", width=1.0)
    for x in (0.45, 4.55):                                     # the desk
        box(c, x - 0.07, 0.08, x + 0.07, 1.0, fill=EDGE)
    c.path([(0.2, 1.1), (4.8, 1.1), (4.65, 1.34), (0.35, 1.34)], closed=True, color="ink", width=1.0, fill=WOOD)
    box(c, 0.2, 0.98, 4.8, 1.1, fill=EDGE)
    box(c, 3.35, 0.62, 4.35, 0.98, fill=WOOD)                  # a drawer
    c.circle((3.85, 0.8), 0.035, color="ink", width=0.8, fill="muted")
    c.path([(0.66, 1.2), (1.04, 1.2), (0.98, 1.27), (0.72, 1.27)], closed=True, color="ink", width=1.0,
           fill=hx("5A6069"))                                  # the lamp
    c.path([(0.85, 1.27), (0.62, 1.72), (0.98, 2.08)], color="ink", width=2.0)
    c.path([(0.9, 2.2), (1.08, 2.02), (1.36, 1.98), (1.0, 2.36)], closed=True, color="ink", width=1.0,
           fill=hx("8A919C"))
    camera(c, 3.35, 1.2, 0.95)
    for k in range(3):                                         # a pile of paper
        box(c, 1.55 + 0.02 * k, 1.2 + 0.035 * k, 2.15 + 0.02 * k, 1.235 + 0.035 * k, fill="white", width=0.7)
    xs = [0.1 + 0.2 * k for k in range(21)]                    # the line and the prints
    c.path([(x, line_at(x)) for x in xs], color="ink", width=0.9)
    for k, x in enumerate((1.05, 2.1, 3.15)):
        y = line_at(x) + 0.02
        box(c, x - 0.36, y - 0.56, x + 0.36, y - 0.02, fill="white")
        box(c, x - 0.3, y - 0.5, x + 0.3, y - 0.08, fill=tint("ink", 0.88), width=0.5)
        for d in (-0.24, 0.24):
            box(c, x + d - 0.025, y - 0.08, x + d + 0.025, y + 0.05, fill=EDGE, width=0.7)
        if k == 0:
            c.circle((x, y - 0.29), 0.14, color="muted", width=0.7, fill=tint("ink", 0.55))
        elif k == 1:
            c.path([(x - 0.24, y - 0.46), (x - 0.04, y - 0.16), (x + 0.08, y - 0.32), (x + 0.15, y - 0.24),
                    (x + 0.26, y - 0.46)], closed=True, color="muted", width=0.7, fill=tint("ink", 0.55))
        else:
            for i, h in enumerate((0.3, 0.2, 0.26)):
                box(c, x - 0.2 + 0.15 * i, y - 0.46, x - 0.1 + 0.15 * i, y - 0.46 + h, color="muted", width=0.7,
                    fill=tint("ink", 0.55))
    box(c, 4.32, 1.72, 5.22, 2.84, fill="white")               # the calendar
    c.circle((4.77, 2.9), 0.025, color="ink", width=0.8, fill="ink")
    mid(c, 4.77, 2.66, "August")
    mid(c, 4.77, 2.46, "1978")
    for d in range(31):                                        # 1 August 1978 was a Tuesday; weeks begin on Monday
        i, j = (d + 1) % 7, (d + 1) // 7
        box(c, 4.405 + 0.106 * i, 2.22 - 0.1 * j, 4.485 + 0.106 * i, 2.29 - 0.1 * j, color="muted", width=0.5,
            fill=tint("ink", 0.85))
    chair(c, 2.55, 0.08, 1.05)
