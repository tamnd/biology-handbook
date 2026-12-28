"""F1, Chapter 10, fig:chapter-map. The path of the chapter: from the resting power of a person and the food that
feeds it, through the power for each kilogram and where it goes among the organs, to power across the range of life
and the wrong ideas to watch for.
"""

from _f1_10 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def glow_person(c, x, y, s=0.16):
    px, bx = x - s * 0.55, x + s * 0.55
    c.circle((px, y + s * 0.62), s * 0.24, width=0.9)                                        # the person
    c.segment((px, y + s * 0.38), (px, y - s * 0.3), width=0.9)
    c.segment((px - s * 0.3, y + s * 0.15), (px + s * 0.3, y + s * 0.15), width=0.9)
    for dx in (-0.22, 0.22):
        c.segment((px, y - s * 0.3), (px + s * dx, y - s * 0.85), width=0.9)
    c.circle((bx, y + s * 0.1), s * 0.3, width=0.9)                                          # the bulb and its rays
    c.rounded_rect(bx - s * 0.12, y - s * 0.42, bx + s * 0.12, y - s * 0.2, s * 0.03, width=0.7)
    for a, b in ((0.42, 0.0), (0.3, 0.3), (0.0, 0.42), (-0.3, 0.3), (-0.42, 0.0)):
        c.segment((bx + s * a, y + s * (0.1 + b)), (bx + s * 1.4 * a, y + s * (0.1 + 1.4 * b)), width=0.6)


def plate_flame(c, x, y):
    c.segment((-0.16, -0.08), (0.16, -0.08), width=1.0)
    c.segment((-0.16, -0.08), (-0.08, -0.13), width=1.0)
    c.segment((-0.08, -0.13), (0.08, -0.13), width=1.0)
    c.segment((0.08, -0.13), (0.16, -0.08), width=1.0)
    c.spline([(0.01, 0.16), (0.03, 0.08), (0.08, 0.02), (0.05, -0.05), (-0.05, -0.05), (-0.08, 0.01), (-0.04, 0.07)],
             color="accent", width=1.0, closed=True)


def weight_sun(c, x, y):
    c.path([(-0.18, -0.09), (-0.03, -0.09), (-0.055, 0.03), (-0.155, 0.03)], width=0.9, closed=True)
    c.circle((-0.105, 0.055), 0.025, width=0.8)
    c.circle((0.1, 0.0), 0.05, color="accent", width=0.9)
    for dx, dy in ((1, 0), (0.7, 0.7), (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7), (0, -1), (0.7, -0.7)):
        c.segment((0.1 + 0.07 * dx, 0.07 * dy), (0.1 + 0.1 * dx, 0.1 * dy), color="accent", width=0.7)


def body_organs(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.6, y - s * 0.8, x + s * 0.6, y + s * 0.6, s * 0.3, width=0.9)
    c.circle((x, y + s * 0.9), s * 0.35, width=0.9)
    c.point((x, y + s * 0.9), r=1.4)
    c.point((x + s * 0.15, y - s * 0.05), r=1.4)


def mouse_elephant(c, x, y, s=0.16):
    c.circle((x - s * 0.8, y - s * 0.55), s * 0.16, width=0.9)
    c.circle((x + s * 0.45, y - s * 0.3), s * 0.5, width=0.9)
    c.segment((x - s * 0.9, y + s * 0.95), (x + s * 0.9, y + s * 0.45), color="muted", width=1.0)


STOPS = [
    (glow_person, ["The hundred-", "watt animal"]),
    (plate_flame, ["Food as", "fuel"]),
    (weight_sun, ["Power per", "kilogram"]),
    (body_organs, ["Where the", "power goes"]),
    (mouse_elephant, ["Across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-10-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the hundred-watt animal, a person beside a glowing bulb. Two, food as fuel, a plate"
            " with a flame. Three, power per kilogram, a small weight beside a sun. Four, where the power goes,"
            " a body with shaded organs. Five, power across scales, a mouse and an elephant with a sloping line."
            " Six, wrong ideas to watch for, a warning triangle. The first two fix the resting power, the next"
            " two divide it, and the last two carry it across life.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.25)
