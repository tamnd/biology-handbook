"""F4, Chapter 5, fig:chapter-map. The path of the chapter: from what a sample stands for, through the fair draw and

the ways it goes wrong, to why size does not mend bias and how to draw places at random in the field.
"""

from _f4_05 import w  # noqa: F401
from bhb.figlib import figure, tint


def circle_in_circle(c, x, y):
    c.circle((x, y), 0.22, width=0.9)
    c.circle((x, y), 0.08, width=0.9, fill=tint("ink", 0.2))


def die_over_list(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.22, x + 0.02, y + 0.02, 0.05, width=0.9)
    for (dx, dy) in [(-0.13, -0.05), (-0.1, -0.1), (-0.05, -0.13)]:
        c.point((x + dx, y + dy), r=0.9)
    for k in range(3):
        c.segment((x - 0.02, y + 0.16 - k * 0.1), (x + 0.22, y + 0.16 - k * 0.1), color="muted", width=0.8)


def scoop(c, x, y):
    c.arc((x, y - 0.02), 0.2, 180, 360, width=0.9)
    c.segment((x - 0.2, y - 0.02), (x - 0.34, y + 0.18), width=0.9)
    for dx in (-0.12, 0.0, 0.12):
        c.point((x + dx, y - 0.06), r=0.9)


def two_targets(c, x, y):
    for cx in (x - 0.14, x + 0.14):
        c.circle((cx, y), 0.16, color="muted", width=0.8)
        c.point((cx + 0.07, y + 0.03), r=0.9)
    c.segment((x - 0.14, y - 0.22), (x - 0.14, y - 0.22), width=0.6)


def shaded_grid(c, x, y):
    x0, y0, x1, y1 = x - 0.22, y - 0.2, x + 0.22, y + 0.2
    c.polygon([(x0, y0 + 0.13), (x0 + 0.147, y0 + 0.13), (x0 + 0.147, y0 + 0.27), (x0, y0 + 0.27)],
              width=0.7, fill=tint("accent", 0.8))
    c.polygon([(x0 + 0.294, y0), (x1, y0), (x1, y0 + 0.13), (x0 + 0.294, y0 + 0.13)],
              width=0.7, fill=tint("accent", 0.8))
    for k in range(4):
        c.segment((x0 + k * 0.147, y0), (x0 + k * 0.147, y1), color="muted", width=0.7)
    for k in range(4):
        c.segment((x0, y0 + k * 0.133), (x1, y0 + k * 0.133), color="muted", width=0.7)


STOPS = [
    (1.0, circle_in_circle, "1", ["What a sample", "stands for"]),
    (3.0, die_over_list, "2", ["Every member", "a known chance"]),
    (5.0, scoop, "3", ["How a sample", "goes wrong"]),
    (7.0, two_targets, "4", ["A bigger", "biased sample"]),
    (9.0, shaded_grid, "5", ["Drawing places", "at random"]),
]


@figure("f4-05-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, what a sample stands"
            " for, a small circle inside a large one. Two, every member a known chance, a die above a list of names."
            " Three, how a sample goes wrong, a scoop taking only the near plants in a field. Four, a bigger biased"
            " sample, two targets both off centre, one with few holes and one with many. Five, drawing places at"
            " random, a grid of squares with a few shaded. The first stop says what a sample is for, the next three"
            " build and guard the fair draw, and the last puts it to work.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
