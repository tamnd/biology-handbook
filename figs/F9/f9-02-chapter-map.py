"""F9, Chapter 2, fig:f9-02-chapter-map. The six stops of the chapter. Not to scale."""

from _f9_02 import CODE, drop, net, rect, w, words  # noqa: F401
from bhb.figlib import figure


def two_drops(c, x, y):
    drop(c, x - 0.36, y - 0.1, 0.26, "ink")
    drop(c, x + 0.36, y - 0.1, 0.26, "accent")


def wall(c, x, y):
    rect(c, x - 0.75, y - 0.4, x - 0.15, y + 0.45)
    rect(c, x + 0.15, y - 0.4, x + 0.75, y + 0.45)
    rect(c, x - 0.15, y - 0.48, x + 0.15, y + 0.53, fill="muted")


def book(c, x, y):
    c.polygon([(x, y - 0.3), (x - 0.62, y - 0.2), (x - 0.62, y + 0.42), (x, y + 0.32)], fill="white", width=1.0)
    c.polygon([(x, y - 0.3), (x + 0.62, y - 0.2), (x + 0.62, y + 0.42), (x, y + 0.32)], fill="white", width=1.0)
    for k in range(3):
        c.segment((x - 0.5, y + 0.24 - 0.15 * k), (x - 0.12, y + 0.17 - 0.15 * k), color="muted", width=0.8)
        c.segment((x + 0.12, y + 0.17 - 0.15 * k), (x + 0.5, y + 0.24 - 0.15 * k), color="muted", width=0.8)


def table(c, x, y):
    for j in range(4):
        for i in range(3):
            red = j == 0 and i == 2
            rect(c, x - 0.66 + 0.44 * i, y - 0.42 + 0.24 * j, x - 0.22 + 0.44 * i, y - 0.18 + 0.24 * j,
                 fill="accent" if red else "white", width=0.8)


def arm(c, x, y):
    c.rounded_rect(x - 0.75, y - 0.22, x + 0.75, y + 0.28, 0.12, color="ink", fill="white", width=1.0)
    rect(c, x - 0.12, y - 0.32, x + 0.12, y + 0.38, fill="accent", width=0.9)


def gap(c, x, y):
    c.segment((x - 0.8, y), (x - 0.38, y), color="accent", width=2.6)
    c.segment((x + 0.38, y), (x + 0.8, y), color="ink", width=2.6)
    c.segment((x - 0.38, y - 0.36), (x - 0.38, y + 0.36), color="accent", width=1.2)
    c.segment((x + 0.38, y - 0.36), (x + 0.38, y + 0.36), color="ink", width=1.2)
    net(c, x - 0.38, x + 0.38, y - 0.36, y + 0.36, width=0.8, rows=3, cols=5)


STOPS = [(two_drops, "Two bloods"), (wall, "The wall"), (book, "Padua"), (table, "The sum"), (arm, "The tied arm"),
         (gap, "The gap")]


@figure("f9-02-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six numbered stops from left to right. Each has a small icon and a title, above or below the path"
            " in turn. Two bloods: a dark drop and a bright drop. The wall: two boxes with a thick wall between them."
            " Padua: an open book. The sum: a small table with one red field. The tied arm: a bar with a band. The gap:"
            " two vessels joined by a net of fine lines.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.55 + 2.5 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="accent" if k == 3 else "ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.1 if up else 2.35)
        words(c, x, 6.5 if up else 0.95, [title])
