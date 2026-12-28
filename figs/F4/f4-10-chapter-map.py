"""F4, Chapter 10, fig:chapter-map. The path of the chapter: build the p value from the null distribution, guard its

meaning, draw the line of significance, name the two mistakes, and see why a significant result can still be wrong.
"""

from _f4_10 import CODE, bell, stop_path, tick_cross, w  # noqa: F401
from bhb.figlib import figure, tint


def mini_mound(c, x, y, peak=0.28, shade=False):
    base = y - 0.13
    if shade:
        tail = [p for p in bell(x, peak, 0.095, base=base, x0=x - 0.27, x1=x + 0.27, n=54) if p[0] >= x + 0.115]
        c.polygon([(tail[0][0], base)] + tail + [(tail[-1][0], base)], color=None, width=0, fill="accent")
    c.path(bell(x, peak, 0.095, base=base, x0=x - 0.27, x1=x + 0.27, n=54), width=1.0)
    c.segment((x - 0.28, base), (x + 0.28, base), width=0.8, color="mutedtext")


def tail_icon(c, x, y):
    mini_mound(c, x, y, shade=True)


def not_icon(c, x, y):
    mini_mound(c, x, y - 0.06, peak=0.17, shade=True)
    c.rounded_rect(x - 0.12, y + 0.06, x + 0.12, y + 0.19, 0.02, width=0.8)
    c.segment((x - 0.08, y + 0.125), (x + 0.08, y + 0.125), color="mutedtext", width=0.8)
    tick_cross(c, x, y + 0.125, s=0.1)


def line_icon(c, x, y):
    mini_mound(c, x, y, shade=True)
    c.segment((x + 0.115, y - 0.17), (x + 0.115, y + 0.2), color="ink", width=1.3)


def grid_icon(c, x, y):
    s = 0.19
    for i, j in ((-1, 0), (0, -1), (-1, -1), (0, 0)):
        c.rounded_rect(x + i * s, y + j * s, x + (i + 1) * s, y + (j + 1) * s, 0.005, width=0.9,
                       fill=tint("accent", 0.5) if i != j else None)


def tree_icon(c, x, y):
    for sx in (-1, 1):
        c.segment((x, y + 0.2), (x + sx * 0.12, y + 0.01), width=0.9)
        for d in (-0.065, 0.065):
            c.segment((x + sx * 0.12, y + 0.01), (x + sx * 0.12 + d, y - 0.17), width=0.9)
            c.point((x + sx * 0.12 + d, y - 0.17), r=1.6, color="accent" if (sx, d) == (-1, -0.065) else "ink")


STOPS = [
    (tail_icon, "1", ["What the p", "value is"]),
    (not_icon, "2", ["What it", "is not"]),
    (line_icon, "3", ["The line", "you draw"]),
    (grid_icon, "4", ["Two kinds", "of mistake"]),
    (tree_icon, "5", ["When it is", "still wrong"]),
]

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, what the p value is, a mound"
       " with a shaded tail. Two, what it is not, the same mound with a cross through a wrong label. Three, the line"
       " you draw, a mound with a vertical line cutting off the tail. Four, two kinds of mistake, a small two-by-two"
       " grid. Five, when significant is still wrong, a tree splitting into branches. The first stop builds the"
       " number, the second guards its meaning, and the last three put it to work.")


@figure("f4-10-chapter-map", size=(w(0.9), 2.1), alt=ALT)
def chapter_map(c):
    stop_path(c, STOPS)
