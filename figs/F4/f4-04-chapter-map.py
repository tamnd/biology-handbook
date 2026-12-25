"""F4, Chapter 4, fig:chapter-map. The path of the chapter: from the unit and the two kinds of repeat, through the

common fault and why it fools you, to the plain cure.
"""

from _f4_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def syringe_mouse(c, x, y):
    c.rounded_rect(x - 0.16, y - 0.1, x + 0.1, y + 0.1, 0.08, width=0.9)        # mouse body
    c.circle((x + 0.16, y + 0.02), 0.07, width=0.9)                            # head
    c.segment((x - 0.02, y + 0.32), (x - 0.02, y + 0.14), width=0.9, arrow="->")  # syringe down


def mouse_and_cells(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.1, x - 0.02, y + 0.1, 0.06, width=0.9)       # one mouse
    for dx, dy in ((0.14, 0.12), (0.2, -0.02), (0.14, -0.14)):
        c.point((x + dx, y + dy), r=1.2)                                       # a stack of cells


def crossed_cloud(c, x, y):
    for dx, dy in ((-0.14, 0.08), (0.0, 0.14), (0.14, 0.06), (-0.08, -0.08), (0.1, -0.1)):
        c.point((x + dx, y + dy), r=1.1, color="mutedtext")
    c.segment((x - 0.22, y + 0.2), (x + 0.22, y - 0.2), color="accent", width=1.1)


def shrinking_bar(c, x, y):
    c.segment((x - 0.16, y - 0.2), (x - 0.16, y + 0.2), width=1.0)             # wide bar
    c.segment((x + 0.16, y - 0.06), (x + 0.16, y + 0.06), width=1.0)           # narrow bar
    c.segment((x - 0.16, y - 0.24), (x + 0.16, y - 0.24), color="muted", width=0.8, arrow="->")


def three_to_one(c, x, y):
    for dy in (0.16, 0.0, -0.16):
        c.point((x - 0.18, y + dy), r=1.1, color="mutedtext")
    c.segment((x - 0.04, y), (x + 0.1, y), color="muted", width=0.8, arrow="->")
    c.point((x + 0.2, y), r=2.0)


STOPS = [
    (1.0, syringe_mouse, "1", ["What gets", "the treatment"]),
    (3.0, mouse_and_cells, "2", ["Two kinds", "of repeat"]),
    (5.0, crossed_cloud, "3", ["The common", "fault"]),
    (7.0, shrinking_bar, "4", ["Why it", "fools you"]),
    (9.0, three_to_one, "5", ["Doing it", "right"]),
]


@figure("f4-04-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, what gets the"
            " treatment, a syringe pointing at a single mouse. Two, two kinds of repeat, one mouse beside a stack of"
            " cells. Three, the common fault, a crossed-out cloud of dots. Four, why it fools you, a wide error bar"
            " shrinking to a narrow one. Five, doing it right, three dots each becoming one dot. The first two stops"
            " build the unit and the kinds of repeat, the third names the fault, the fourth shows why it fools you,"
            " and the last shows the cure.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
