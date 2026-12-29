"""F7, Chapter 12, fig:f7-12-opening-plate. An old radio with all its nine parts, and the same radio without part 7."""

import math

from _f7_12 import CODE, PALE, SHADE, inch, say  # noqa: F401
from bhb.figlib import figure


WIDE, HIGH = 2.45, 1.62


def part(c, k, x, y):
    """Part k of nine: resistors with rings, cans and coils in turn."""
    kind = (0, 1, 0, 2, 1, 0, 1, 2, 0)[k - 1]
    if kind == 0:
        c.segment((x, y - 0.19), (x, y + 0.19), color="ink", width=0.8)
        c.rounded_rect(x - 0.045, y - 0.12, x + 0.045, y + 0.12, 0.03, fill="#E9D9B4", color="ink", width=0.7)
        for j, f in enumerate(("#B5532E", "#2B3442", "#D9A95B")):
            c.rounded_rect(x - 0.045, y + 0.05 - 0.06 * j, x + 0.045, y + 0.075 - 0.06 * j, 0.002, fill=f, color=None)
    elif kind == 1:
        c.segment((x - 0.03, y - 0.19), (x - 0.03, y), color="ink", width=0.8)
        c.segment((x + 0.03, y - 0.19), (x + 0.03, y), color="ink", width=0.8)
        c.rounded_rect(x - 0.075, y - 0.1, x + 0.075, y + 0.17, 0.03, fill=SHADE, color="ink", width=0.7)
    else:
        for j in range(4):
            c.circle((x, y - 0.11 + 0.075 * j), 0.055, color="#A5672A", width=1.3)


def note(c, x, y, s=1.0):
    c.circle((x, y), 0.055 * s, fill="ink", color=None)
    c.polyline([(x + 0.05 * s, y), (x + 0.05 * s, y + 0.26 * s), (x + 0.15 * s, y + 0.18 * s)], color="ink", width=1.3)


def radio(c, x0, whole):
    c.rounded_rect(x0, 0, x0 + WIDE, HIGH, 0.12, fill="#EAD9BF", color="ink", width=1.1)
    c.rounded_rect(x0 + 0.09, 0.09, x0 + WIDE - 0.09, HIGH - 0.09, 0.06, fill="#FBF7EC", color="muted", width=0.7)
    m = (x0 + 0.55, 1.13)
    for r, f in ((0.34, SHADE), (0.25, PALE), (0.09, SHADE)):
        c.circle(m, r, fill=f, color="ink", width=0.8)
    c.rounded_rect(x0 + 1.3, 0.92, x0 + 2.2, 1.36, 0.03, fill="white", color="ink", width=0.8)
    for j in range(9):
        c.segment((x0 + 1.38 + 0.092 * j, 1.0), (x0 + 1.38 + 0.092 * j, 1.12 if j % 2 else 1.2), color="muted", width=0.7)
    c.segment((x0 + 1.72, 0.97), (x0 + 1.72, 1.31), color="series2", width=1.2)
    c.segment((x0 + 0.15, 0.41), (x0 + WIDE - 0.15, 0.41), color="muted", width=0.6)
    for k in range(1, 10):
        x = x0 + 0.225 + 0.25 * (k - 1)
        if k == 7 and not whole:
            c.rounded_rect(x - 0.09, 0.4, x + 0.09, 0.8, 0.02, color="series2", width=1.0, dash="dashed")
        else:
            part(c, k, x, 0.6)
        say(c, x, 0.24, str(k), color="series2" if k == 7 else "ink")


@figure(
    "f7-12-opening-plate",
    size=(5.29, 3.1),
    alt=(
        "Two drawings of the open back of one radio. On the left all nine parts are in place and notes come out "
        "of the loudspeaker. On the right part 7 lies beside the radio, its place is empty, and a jagged line "
        "with the word whistle comes out."
    ))
def opening_plate(c):
    inch(c)
    radio(c, 0, True)
    radio(c, 2.8, False)
    for x, y, s in ((0.6, 1.78, 1), (0.95, 1.95, 1.15), (1.35, 1.8, 1), (1.72, 2.02, 1.1)):
        note(c, x, y, s)
    pts = [(3.35 + 0.075 * j, 1.92 + (0.11 if j % 2 else -0.11)) for j in range(13)]
    c.polyline(pts, color="series2", width=1.6)
    say(c, 4.4, 1.92, "whistle", pos="right", gap=0)
    x = 2.8 + 0.225 + 0.25 * 6
    c.arrow((x, 0.04), (x, -0.13), color="series2", width=1.1)
    part(c, 7, x, -0.36)
    say(c, x + 0.16, -0.36, "part 7", pos="right", gap=0, color="series2")
    say(c, 1.22, -0.36, "all nine parts")
