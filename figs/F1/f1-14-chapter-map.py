"""F1, Chapter 14, fig:chapter-map. The path of the chapter: from the unit and the total, through the plants, the
microbes and the animal sliver, to the contest of people against the wild and the wrong ideas to watch for.
"""

from _f1_14 import deer, microbes, person, tree, w
from _f1_map import path_map, warning
from bhb.figlib import figure, tint


def balance(c, x, y, s=0.16):
    c.segment((x, y - s * 0.9), (x, y + s * 0.7), width=0.9)
    c.segment((x - s * 0.35, y - s * 0.9), (x + s * 0.35, y - s * 0.9), width=0.9)
    c.segment((x - s * 0.8, y + s * 0.7), (x + s * 0.8, y + s * 0.7), width=0.9)
    for dx in (-0.8, 0.8):
        c.segment((x + s * dx, y + s * 0.7), (x + s * dx, y), color="muted", width=0.6)
        c.segment((x + s * (dx - 0.35), y - s * 0.2), (x + s * (dx + 0.35), y - s * 0.2), width=0.9)
    c.polygon([(x - s * 1.05, y - s * 0.2), (x - s * 0.98, y + s * 0.12), (x - s * 0.7, y + s * 0.2),
               (x - s * 0.53, y - s * 0.02), (x - s * 0.58, y - s * 0.2)], width=0.6, fill="ink")      # the coal


def wedge(c, x, y, s=0.16):
    c.path([(x - s * 0.8, y - s * 0.4), (x + s * 0.8, y - s * 0.4), (x + s * 0.8, y + s * 0.5)], width=0.9,
           closed=True, fill=tint("ink", 0.85))


def tree_icon(c, x, y, s=0.16):
    tree(c, x, y - s * 0.12, s=s * 1.0)


def micro_icon(c, x, y, s=0.16):
    microbes(c, x, y, s=s * 1.4)


def people_wild(c, x, y, s=0.16):
    person(c, x - s * 0.62, y + s * 0.02, s=s * 1.2)
    deer(c, x + s * 0.5, y - s * 0.3, s=s * 1.0)


STOPS = [
    (balance, ["Weighing life", "in carbon"]),
    (tree_icon, ["The plants", "win"]),
    (micro_icon, ["The", "microbes"]),
    (wedge, ["The animal", "sliver"]),
    (people_wild, ["People against", "the wild"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-14-chapter-map", size=(w(0.95), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, weighing life in carbon, a balance with a lump of coal. Two, the plants win, a tall"
            " tree. Three, the microbes, a cluster of tiny rods. Four, the animal sliver, a thin wedge. Five,"
            " people against the wild, a person beside a small deer. Six, wrong ideas to watch for, a warning"
            " triangle. The first stop sets the unit and the total, the next three weigh the great blocks of"
            " life, the fifth settles the contest, and the last gives the cautions.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.24)
