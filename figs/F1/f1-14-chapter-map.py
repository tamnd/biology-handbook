"""F1, Chapter 14, fig:chapter-map. The path of the chapter: from the unit and the total, through the plants, the

microbes and the animal sliver, to the contest of people against the wild and the wrong ideas to watch for.
"""

from _f1_14 import CODE, deer, microbes, person, tree, w  # noqa: F401
from bhb.figlib import figure, tint


def balance(c, x, y, s=0.16):
    c.segment((x - s * 0.7, y + s * 0.5), (x + s * 0.7, y + s * 0.5), width=0.9)
    c.segment((x, y - s * 0.6), (x, y + s * 0.5), width=0.9)
    c.circle((x - s * 0.5, y + s * 0.1), s * 0.22, width=0.8)
    c.circle((x + s * 0.5, y + s * 0.1), s * 0.22, width=0.8)


def wedge(c, x, y, s=0.16):
    c.path([(x - s * 0.8, y - s * 0.4), (x + s * 0.8, y - s * 0.4), (x + s * 0.8, y + s * 0.5)], width=0.9,
           closed=True, fill=tint("ink", 0.85))


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


def tree_icon(c, x, y, s=0.16):
    tree(c, x, y - s * 0.1, s=s * 1.6)


def micro_icon(c, x, y, s=0.16):
    microbes(c, x, y, s=s * 1.4)


def people_wild(c, x, y, s=0.16):
    person(c, x - s * 0.5, y, s=s * 1.1)
    deer(c, x + s * 0.5, y - s * 0.1, s=s * 0.8)


STOPS = [
    (1.0, balance, "1", ["Weighing life", "in carbon"]),
    (3.3, tree_icon, "2", ["The plants", "win"]),
    (5.6, micro_icon, "3", ["The", "microbes"]),
    (7.9, wedge, "4", ["The animal", "sliver"]),
    (10.2, people_wild, "5", ["People against", "the wild"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-14-chapter-map", size=(w(0.95), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, weighing life in"
            " carbon, a balance. Two, the plants win, a tree. Three, the microbes, a cluster of rods. Four, the"
            " animal sliver, a thin wedge. Five, people against the wild, a person beside a small animal. Six,"
            " wrong ideas to watch for, a warning triangle. The first stop sets the unit and the total, the next"
            " three weigh the great blocks of life, the fifth settles the contest, and the last gives the cautions.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.36, color="muted", width=0.8, fill=tint("ink", 0.96))
        icon(c, x, 0.95)
        c.text((x, 0.42), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
