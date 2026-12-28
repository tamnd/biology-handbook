"""F4, Chapter 4, fig:chapter-map. The path of the chapter: from the unit and the two kinds of repeat, through the

common fault and why it fools you, to the plain cure.
"""

from _f4_04 import mouse, path_map, w
from bhb.figlib import figure


def syringe_mouse(c, x, y):
    mouse(c, x + 0.02, y - 0.24, s=0.22)
    c.rounded_rect(x - 0.06, y + 0.16, x + 0.06, y + 0.42, 0.02, width=0.9)      # the barrel
    c.segment((x, y + 0.42), (x, y + 0.51), width=0.9)                          # the plunger
    c.segment((x - 0.06, y + 0.51), (x + 0.06, y + 0.51), width=0.9)
    c.segment((x, y + 0.16), (x, y - 0.1), width=0.6)                           # the needle, into the back


def mouse_and_cells(c, x, y):
    mouse(c, x - 0.16, y, s=0.19)
    for dy in (0.26, 0.0, -0.26):
        c.circle((x + 0.36, y + dy), 0.09, width=0.8)                           # a stack of cells
        c.point((x + 0.36, y + dy), r=0.7)


def crossed_cloud(c, x, y):
    for dx, dy in ((-0.28, 0.12), (-0.06, 0.28), (0.22, 0.24), (0.34, -0.02), (0.1, 0.06), (-0.14, -0.1),
                   (-0.32, -0.16), (0.02, -0.3), (0.24, -0.24)):
        c.point((x + dx, y + dy), r=1.2, color="mutedtext")
    c.segment((x - 0.42, y + 0.42), (x + 0.42, y - 0.42), color="accent", width=1.3)


def shrinking_bar(c, x, y):
    for dx, half in ((-0.32, 0.34), (0.34, 0.1)):                               # a wide bar, then a narrow one
        c.segment((x + dx, y - half), (x + dx, y + half), width=1.0)
        for dy in (-half, half):
            c.segment((x + dx - 0.08, y + dy), (x + dx + 0.08, y + dy), width=1.0)
    c.segment((x - 0.18, y), (x + 0.2, y), color="muted", width=0.8, arrow="->")


def three_rows_to_dots(c, x, y):
    for dy in (0.28, 0.0, -0.28):
        for dx in (-0.4, -0.28, -0.16):
            c.point((x + dx, y + dy), r=0.9, color="mutedtext")
        c.segment((x - 0.06, y + dy), (x + 0.24, y + dy), color="muted", width=0.7, arrow="->")
        c.point((x + 0.36, y + dy), r=1.9)


STOPS = [
    (1.0, syringe_mouse, "1", ["What gets", "the treatment"]),
    (3.0, mouse_and_cells, "2", ["Two kinds", "of repeat"]),
    (5.0, crossed_cloud, "3", ["The common", "fault"]),
    (7.0, shrinking_bar, "4", ["Why it", "fools you"]),
    (9.0, three_rows_to_dots, "5", ["Doing it", "right"]),
]


@figure("f4-04-chapter-map", size=(w(0.9), 1.6), aspect="equal",
        alt="A path with five stops, left to right, each with a number and a small icon. One, what gets the"
            " treatment, a syringe pointing at a single mouse. Two, two kinds of repeat, one mouse beside a stack of"
            " cells. Three, the common fault, a crossed-out cloud of dots. Four, why it fools you, a wide error bar"
            " shrinking to a narrow one. Five, doing it right, three rows of small dots,"
            " each row becoming one dot. The first two stops build the unit and the kinds of repeat, the third names"
            " the fault, the fourth shows why it fools you, and the last shows the cure.")
def chapter_map(c):
    path_map(c, STOPS)
