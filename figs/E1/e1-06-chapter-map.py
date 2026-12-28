"""E1, Chapter 6, fig:e1-06-chapter-map (index.md). The seven stops of the chapter. Not to scale."""

from _e1_06 import CODE, GREY, PALE, WARM, bell, box, hill, sheet, w, words  # noqa: F401
from bhb.figlib import figure

R = 0.98


def generation(c, x, y):
    for x0, n, dark in ((x - 0.46, 3, 3), (x + 0.5, 2, 3)):
        for k in range(n * 3 if n == 3 else 4):
            i, j = k % n, k // n
            on = k < dark
            c.circle((x0 + (i - (n - 1) / 2) * 0.23, y + (j - (n - 1) / 2) * 0.23), 0.085,
                     fill="accent" if on else PALE, width=0.6)
    c.arrow((x - 0.08, y), (x + 0.26, y), width=0.9)


def falling(c, x, y):
    c.path([(x - 0.6, y + 0.55), (x - 0.6, y - 0.5), (x + 0.65, y - 0.5)], color="muted", width=0.8)
    c.path([(x - 0.6 + 0.06 * t, y - 0.5 + 0.95 / (1 + 0.45 * t)) for t in range(21)], color="accent", width=1.4)


def meeting(c, x, y):
    c.segment((x - 0.62, y), (x + 0.62, y), color="muted", width=0.8, dash="dashed")
    for s in (-1, 1):
        c.path([(x - 0.6 + 0.06 * t, y + s * 0.55 * 0.82 ** t) for t in range(21)], color="accent", width=1.4)


def shapes(c, x, y):
    c.segment((x - 0.72, y - 0.2), (x - 0.32, y + 0.25), color="accent", width=1.4)
    c.path([(x - 0.2 + 0.02 * i, y - 0.2 + 0.45 * bell(i / 20, 0.5, 0.2)) for i in range(21)], color="accent", width=1.4)
    c.path([(x + 0.32 + 0.02 * i, y + 0.25 - 0.45 * bell(i / 20, 0.5, 0.2)) for i in range(21)], color="accent",
           width=1.4)


def cloud(c, x, y):
    for a, b in ((-.5, -.3), (-.42, -.02), (-.3, -.38), (-.24, .08), (-.12, -.22), (-.05, .2), (.03, -.08), (.12, .3),
                 (.2, -.12), (.3, .18), (.38, .45), (.5, .12)):
        c.point((x + a, y + b), color="muted", r=1.5)
    c.segment((x - 0.62, y - 0.3), (x + 0.62, y + 0.36), color="accent", width=1.4)


def shifted(c, x, y):
    c.segment((x - 0.72, y - 0.35), (x + 0.75, y - 0.35), color="muted", width=0.8)
    hill(c, x - 0.7, x + 0.35, y - 0.35, 0.75, color="muted", dash="dashed")
    hill(c, x - 0.35, x + 0.7, y - 0.35, 0.75, color="accent", width=1.4)


def parts(c, x, y):
    box(c, x - 0.65, y - 0.18, x + 0.2, y + 0.18, fill="accent")
    box(c, x + 0.2, y - 0.18, x + 0.65, y + 0.18, fill=GREY)


STOPS = [
    (1.6, 5.5, generation, "1", "one generation"),
    (5.0, 5.5, falling, "2", "many generations"),
    (8.4, 5.5, meeting, "3", "heterozygote advantage"),
    (11.8, 5.5, shapes, "4", "three shapes"),
    (11.8, 1.95, cloud, "5", "parents and young"),
    (7.0, 1.95, shifted, "6", "the breeder's equation"),
    (2.2, 1.95, parts, "7", "Price's equation"),
]


@figure("e1-06-chapter-map", size=(w(1), 7.0 / 2.54), aspect="equal",
        alt="A path with seven stops, four in the upper row from left to right and three in the lower row from right to"
            " left, each with a small picture in a circle. 1, one generation: dots in two shades, fewer after an arrow."
            " 2, many generations: a falling curve that flattens. 3, heterozygote advantage: two curves that meet on"
            " one level. 4, three shapes: a slope, a hill and a valley. 5, parents and young: a cloud of points with a"
            " line. 6, the breeder's equation: two hills, one a little to the right of the other. 7, Price's equation:"
            " a bar split in two parts.")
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
