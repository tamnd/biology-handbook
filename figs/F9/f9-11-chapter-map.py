"""F9, Chapter 11, fig:f9-11-chapter-map (index.md). The six stops of the chapter, each with a small drawing."""

from _f9_11 import GREEN, STRAW, WOOD, door, ear, rect, sheet, w, words
from bhb.figlib import figure, tint


def mountain(c, x, y):
    c.polygon([(x - 1.05, y - 0.7), (x - 0.3, y + 0.75), (x + 0.05, y + 0.2), (x + 0.3, y + 0.5), (x + 1.05, y - 0.7)],
              fill=tint(GREEN, 0.6), color="ink", width=0.9)
    c.polygon([(x - 0.51, y + 0.34), (x - 0.3, y + 0.75), (x - 0.04, y + 0.34), (x - 0.2, y + 0.24), (x - 0.33, y + 0.38)],
              fill="white", color="ink", width=0.7)
    ear(c, x + 0.45, y - 0.68, 1.15, STRAW)


def shelf(c, x, y):
    for k, yy in enumerate((y - 0.7, y, )):
        for j in range(4):
            f = STRAW if (j + k) % 3 == 0 else tint(WOOD, 0.6)
            rect(c, x - 0.86 + 0.44 * j, yy + 0.06, x - 0.86 + 0.44 * j + 0.37, yy + 0.5, fill=f, width=0.7)
        c.path([(x - 1.0, yy), (x + 1.0, yy)], color="ink", width=1.4)
    for s in (-1, 1):
        c.path([(x + s * 1.0, y - 0.75), (x + s * 1.0, y + 0.7)], color="ink", width=1.2)


def form(c, x, y):
    rect(c, x - 0.6, y - 0.75, x + 0.6, y + 0.75, width=0.9)
    for k in range(4):
        yy = y + 0.48 - 0.32 * k
        c.path([(x - 0.42, yy), (x + 0.05, yy)], color="muted", width=0.7)
        rect(c, x + 0.2, yy - 0.1, x + 0.4, yy + 0.1, width=0.6)
        if k != 2:
            c.path([(x + 0.22, yy + 0.02), (x + 0.3, yy - 0.07), (x + 0.46, yy + 0.16)], color="accent", width=1.2)


def chair(c, x, y):
    c.path([(x - 1.0, y + 0.12), (x + 0.28, y + 0.12)], color="ink", width=2.2)
    for xx in (x - 0.9, x + 0.16):
        c.path([(xx, y + 0.12), (xx, y - 0.7)], color="ink", width=1.0)
    sheet(c, x - 0.45, y + 0.42, 0.36, 0.44, lines=2, width=0.7)
    c.path([(x + 0.4, y - 0.18), (x + 0.95, y - 0.18)], color="accent", width=1.8)
    c.path([(x + 0.95, y - 0.7), (x + 0.95, y + 0.68)], color="accent", width=1.4)
    c.path([(x + 0.45, y - 0.18), (x + 0.45, y - 0.7)], color="accent", width=1.4)


def sealed(c, x, y):
    door(c, x, y - 0.72, 0.85, 1.42)


def hall(c, x, y):
    c.polygon([(x - 0.22, y + 0.2), (x + 0.22, y + 0.2), (x + 0.3, y + 0.72), (x - 0.3, y + 0.72)], fill=tint(WOOD, 0.5), color="ink", width=0.8)
    for k in range(3):
        for j in range(7):
            c.circle((x - 0.9 + 0.3 * j, y - 0.08 - 0.28 * k), 0.09, color="accent" if (k, j) == (1, 4) else "ink",
                     fill="accent" if (k, j) == (1, 4) else tint("muted", 0.5), width=0.5)


STOPS = [(mountain, ["The homes", "of crops"]), (shelf, ["A collection"]), (form, ["The promise"]),
         (chair, ["The arrests"]), (sealed, ["The siege"]), (hall, ["August 1948"])]


@figure("f9-11-chapter-map", size=(w(1), 2.45), aspect="equal",
        alt="A path with six numbered stops, each with an icon. The homes of crops: a mountain with an ear of wheat. A "
            "collection: a shelf with boxes. The promise: a form with ticks. The arrests: an empty chair at a desk. The "
            "siege: a sealed door. August 1948: a lectern with rows of dots.")
def chapter_map(c):
    c.view(0, 15.87, 0.1, 7.45)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x, up = 1.6 + 2.5 * k, k % 2 == 0
        c.circle((x, 3.75), 0.34, color="ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.2 if up else 2.3)
        words(c, x, 6.75 if up else 0.9, title, 0.56)
