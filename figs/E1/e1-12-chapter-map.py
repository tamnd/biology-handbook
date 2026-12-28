"""E1, Chapter 12, fig:e1-12-chapter-map (index.md). The seven stops of the chapter. Not to scale."""

from _e1_12 import CODE, FAINT, GREY, PALE, WARM, box, disc, ellipse, fly, rod, sheet, w, wedge, words  # noqa: F401
from bhb.figlib import figure

R = 0.98


def frog(c, x, y, s, fill):
    ellipse(c, x, y, 0.3 * s, 0.4 * s, 0, fill=fill, width=0.7)
    ellipse(c, x, y + 0.42 * s, 0.25 * s, 0.19 * s, 0, fill=fill, width=0.7)
    for d in (-1, 1):
        c.circle((x + d * 0.17 * s, y + 0.55 * s), 0.075 * s, fill="ink", color=None)
        c.path([(x + d * 0.24 * s, y - 0.2 * s), (x + d * 0.55 * s, y + 0.02 * s), (x + d * 0.42 * s, y - 0.42 * s)],
               color="ink", width=1.0)
        c.path([(x + d * 0.26 * s, y + 0.2 * s), (x + d * 0.5 * s, y + 0.3 * s)], color="ink", width=1.0)


def frogs(c, x, y):
    frog(c, x - 0.4, y - 0.05, 0.72, WARM)
    frog(c, x + 0.4, y - 0.05, 0.72, GREY)


def fences(c, x, y):
    c.segment((x - 0.75, y - 0.45), (x + 0.75, y - 0.45), color="ink", width=0.8)
    for k, h in enumerate((1.0, 0.72, 0.46, 0.24)):
        box(c, x - 0.66 + 0.36 * k, y - 0.45, x - 0.48 + 0.36 * k, y - 0.45 + h, fill=WARM, width=0.6)


def isthmus(c, x, y):
    c.spline([(x - 0.72, y + 0.5), (x - 0.2, y + 0.18), (x + 0.3, y + 0.3), (x + 0.78, y + 0.05), (x + 0.72, y - 0.3),
              (x + 0.3, y - 0.05), (x - 0.2, y - 0.15), (x - 0.78, y + 0.2)], closed=True, fill=GREY, width=0.8)
    for a, b in ((-0.1, 0.62), (0.35, 0.58)):
        c.path([(x + a - 0.18, y + b), (x + a - 0.06, y + b + 0.07), (x + a + 0.06, y + b), (x + a + 0.18, y + b + 0.07)],
               color="accent", width=0.9)
    for a, b in ((-0.35, -0.45), (0.2, -0.55), (0.0, -0.78)):
        c.path([(x + a - 0.18, y + b), (x + a - 0.06, y + b + 0.07), (x + a + 0.06, y + b), (x + a + 0.18, y + b + 0.07)],
               color="accent", width=0.9)


def jars(c, x, y):
    for d, f in ((-0.4, WARM), (0.4, GREY)):
        box(c, x + d - 0.29, y - 0.55, x + d + 0.29, y - 0.32, fill=f, width=0.6)
        c.path([(x + d - 0.29, y + 0.42), (x + d - 0.29, y - 0.55), (x + d + 0.29, y - 0.55), (x + d + 0.29, y + 0.42)],
               color="ink", width=1.0)
        c.segment((x + d - 0.35, y + 0.45), (x + d + 0.35, y + 0.45), color="ink", width=2.0)
        fly(c, x + d - 0.09, y + 0.18, 0.13)
        fly(c, x + d + 0.1, y - 0.12, 0.13)


def misfit(c, x, y):
    wedge(c, x - 0.32, y, 0.3)
    disc(c, x + 0.36, y, 0.3)


def new_plant(c, x, y):
    for k in range(4):
        rod(c, x - 0.58 + 0.13 * k + 0.05 * (k // 2), y, 0.6, WARM if k < 2 else GREY)
    c.path([(x + 0.42, y - 0.62), (x + 0.42, y + 0.12)], color="ink", width=1.1)
    for turn in range(0, 360, 45):
        import math
        a = math.radians(turn)
        ellipse(c, x + 0.42 + 0.2 * math.cos(a), y + 0.25 + 0.2 * math.sin(a), 0.14, 0.06, turn, fill=WARM, width=0.5)
    c.circle((x + 0.42, y + 0.25), 0.1, fill=GREY, width=0.6)


def overlap(c, x, y):
    c.circle((x - 0.27, y), 0.5, fill=WARM, width=0.8)
    c.circle((x + 0.27, y), 0.5, fill=PALE, width=0.8)
    ellipse(c, x, y, 0.2, 0.42, 0, fill=GREY, width=0.8)


STOPS = [
    (1.6, 5.5, frogs, "1", "what is a species"),
    (5.0, 5.5, fences, "2", "many barriers"),
    (8.4, 5.5, isthmus, "3", "a sea cut in two"),
    (11.8, 5.5, jars, "4", "two foods"),
    (11.8, 1.95, misfit, "5", "two changes"),
    (7.0, 1.95, new_plant, "6", "new in a field"),
    (2.2, 1.95, overlap, "7", "meeting again"),
]


@figure("e1-12-chapter-map", size=(w(1), 7.0 / 2.54), aspect="equal",
        alt="A path with seven stops, four in the upper row from left to right and three in the lower row from right to"
            " left. Stop 1, what is a species: two frogs. Stop 2, many barriers: four fences in a row, each lower than"
            " the one before. Stop 3, a sea cut in two: a strip of land between two patches of water. Stop 4, two foods:"
            " two jars with flies. Stop 5, two changes: a wedge and a disc that do not fit. Stop 6, new in a field: a"
            " flower with a doubled set of rods. Stop 7, meeting again: two shaded areas that overlap.")
def chapter_map(c):
    sheet(c, 13.4, 7.0)
    for (xa, ya, *_), (xb, yb, *_) in zip(STOPS, STOPS[1:]):
        if ya == yb:
            s = 1 if xb > xa else -1
            c.arrow((xa + s * (R + 0.08), ya), (xb - s * (R + 0.08), yb), color="muted", width=1.2)
        else:
            c.arrow((xa, ya - R - 0.72), (xb, yb + R + 0.08), color="muted", width=1.2)
    for x, y, icon, n, name in STOPS:
        c.circle((x, y), R, fill="white", width=1.0)
        icon(c, x, y)
        words(c, x - R + 0.05, y + R - 0.05, n)
        words(c, x, y - R - 0.36, name)
