"""F1, Chapter 11, fig:chapter-map. The path of the chapter: the ten to one story, the count of your own cells, the red
cell majority, the count of the passengers, the ratio, and the wrong ideas.
"""

from _f1_11 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def old_book(c, x, y):
    c.rounded_rect(-0.78, -0.5, 0.78, 0.5, 0.06, width=1.0, fill="white")
    c.segment((-0.6, -0.5), (-0.6, 0.5), color="muted", width=0.7)                # the spine
    c.text((0.09, 0.0), "10:1", size="footnotesize")


def thirty_blocks(c, x, y):
    for i in range(6):
        for j in range(5):
            x0, y0 = -0.63 + 0.21 * i, -0.53 + 0.21 * j
            c.rounded_rect(x0, y0, x0 + 0.19, y0 + 0.19, 0.02, width=0.6, fill="white")


def red_cells(c, x, y):
    for px, py in ((-0.42, 0.3), (0.05, 0.42), (0.48, 0.2), (-0.15, -0.02), (-0.5, -0.25), (0.3, -0.2),
                   (-0.08, -0.48)):
        c.circle((px, py), 0.19, color="accent", width=0.8, fill="white")
        c.circle((px, py), 0.07, color="accent", width=0.5)


def passengers(c, x, y):
    c.circle((0.0, 0.52), 0.2, width=0.9, fill="white")
    c.rounded_rect(-0.32, -0.72, 0.32, 0.28, 0.16, width=0.9, fill="white")
    c.spline([(-0.16, -0.05), (0.16, -0.05), (0.16, -0.22), (-0.16, -0.22), (-0.16, -0.39), (0.14, -0.39)],
             color="accent", width=1.6)                                          # the gut


def near_balance(c, x, y):
    c.segment((0.0, -0.6), (0.0, 0.45), width=0.9)
    c.segment((-0.25, -0.6), (0.25, -0.6), width=0.9)
    c.segment((-0.55, 0.48), (0.55, 0.42), width=0.9)
    for s, top in ((-1, 0.48), (1, 0.42)):
        for dx in (-0.22, 0.22):
            c.segment((0.55 * s, top), (0.55 * s + dx, top - 0.5), color="muted", width=0.6)
        c.segment((0.55 * s - 0.24, top - 0.5), (0.55 * s + 0.24, top - 0.5), width=1.0)


STOPS = [
    (old_book, ["The ten to", "one story"]),
    (thirty_blocks, ["Counting", "your own cells"]),
    (red_cells, ["The red cell", "majority"]),
    (passengers, ["Counting the", "passengers"]),
    (near_balance, ["The ratio is", "about one"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-11-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the ten to one story, an old book with a large ratio on its cover. Two, counting your"
            " own cells, a stack of thirty blocks. Three, the red cell majority, a cluster of small discs. Four,"
            " counting the passengers, a body with the gut shaded. Five, the ratio is about one, a balance with"
            " two near-equal pans. Six, wrong ideas to watch for, a warning triangle. The first stop sets the"
            " question, the next three build the two counts, and the fifth draws the answer.")
def chapter_map(c):
    path_map(c, STOPS, fit=1.0)
