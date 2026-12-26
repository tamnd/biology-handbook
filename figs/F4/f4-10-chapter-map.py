"""F4, Chapter 10, fig:chapter-map. The path of the chapter: build the p value from the null distribution, guard its

meaning, draw the line of significance, name the two mistakes, and see why a significant result can still be wrong.
"""

from _f4_10 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def mini_mound(c, x, y, shade_tail=False):
    pts = [(x - 0.26, y - 0.12), (x - 0.13, y - 0.12), (x, y + 0.14), (x + 0.13, y - 0.12), (x + 0.26, y - 0.12)]
    c.spline([(x - 0.26, y - 0.12), (x - 0.1, y + 0.02), (x, y + 0.14), (x + 0.1, y + 0.02),
              (x + 0.26, y - 0.12)], width=0.9)
    c.segment((x - 0.26, y - 0.12), (x + 0.26, y - 0.12), width=0.7, color="mutedtext")
    if shade_tail:
        c.polygon([(x + 0.16, y - 0.12), (x + 0.26, y - 0.12), (x + 0.16, y - 0.02)],
                  width=0.0, fill=tint("accent", 0.6))
    return pts


def tail_icon(c, x, y):
    mini_mound(c, x, y, shade_tail=True)


def not_icon(c, x, y):
    mini_mound(c, x, y)
    c.segment((x - 0.2, y - 0.18), (x + 0.2, y + 0.18), color="accent", width=1.1)


def line_icon(c, x, y):
    mini_mound(c, x, y, shade_tail=True)
    c.segment((x + 0.14, y - 0.16), (x + 0.14, y + 0.16), color="ink", width=1.1)


def grid_icon(c, x, y):
    c.rounded_rect(x - 0.18, y - 0.18, x + 0.18, y + 0.18, 0.02, width=0.9)
    c.segment((x, y - 0.18), (x, y + 0.18), width=0.8)
    c.segment((x - 0.18, y), (x + 0.18, y), width=0.8)
    c.point((x - 0.09, y + 0.09), r=1.3, color="accent")
    c.point((x + 0.09, y - 0.09), r=1.3, color="accent")


def tree_icon(c, x, y):
    c.segment((x, y + 0.16), (x - 0.18, y - 0.08), width=0.8)
    c.segment((x, y + 0.16), (x + 0.18, y - 0.08), width=0.8)
    c.segment((x - 0.18, y - 0.08), (x - 0.26, y - 0.2), width=0.7)
    c.segment((x - 0.18, y - 0.08), (x - 0.1, y - 0.2), width=0.7)
    c.segment((x + 0.18, y - 0.08), (x + 0.1, y - 0.2), width=0.7)
    c.segment((x + 0.18, y - 0.08), (x + 0.26, y - 0.2), width=0.7)
    c.point((x - 0.26, y - 0.2), r=1.2, color="accent")


STOPS = [
    (1.0, tail_icon, "1", ["What the p", "value is"]),
    (3.0, not_icon, "2", ["What it", "is not"]),
    (5.0, line_icon, "3", ["The line", "you draw"]),
    (7.0, grid_icon, "4", ["Two kinds", "of mistake"]),
    (9.0, tree_icon, "5", ["When it is", "still wrong"]),
]

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, what the p value is, a mound"
       " with a shaded tail. Two, what it is not, the same mound with a cross through a wrong label. Three, the line"
       " you draw, a mound with a vertical line cutting off the tail. Four, two kinds of mistake, a small two-by-two"
       " grid. Five, when significant is still wrong, a tree splitting into branches. The first stop builds the"
       " number, the second guards its meaning, and the last three put it to work.")


@figure("f4-10-chapter-map", size=(w(0.9), 2.1), aspect="auto", alt=ALT)
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
