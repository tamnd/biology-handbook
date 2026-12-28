"""E1, Chapter 14, fig:e1-14-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

from _e1_14 import CODE, cup, gene, lines, oval, stickleback, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.45
R = 0.38
OLD = tint("ink", 0.65)


def copy(c, x, y):
    gene(c, x - 0.1, x + 0.1, y + 0.15, h=0.07, fill=OLD)
    c.path([(x, y + 0.05), (x, y - 0.06)], color="ink", width=0.8, arrow="->")
    gene(c, x - 0.24, x - 0.04, y - 0.15, h=0.07, fill=OLD)
    gene(c, x + 0.04, x + 0.24, y - 0.15, h=0.07, fill="accent")


def fates(c, x, y):
    gene(c, x - 0.29, x - 0.11, y, h=0.07, fill="accent")
    for b in (0.2, 0.0, -0.2):
        c.path([(x - 0.07, 0.25 * b + y), (x + 0.27, y + b)], color="ink", width=0.9, arrow="->")


def fish(c, x, y):
    stickleback(c, x - 0.31, y, 0.62, belly=False, width=0.5)


def milk(c, x, y):
    c.polygon([(x - 0.105, y - 0.22), (x + 0.105, y - 0.22), (x + 0.137, y + 0.1), (x - 0.137, y + 0.1)],
              fill=tint("accent", 0.7), color=None)
    c.path([(x - 0.15, y + 0.23), (x - 0.105, y - 0.22), (x + 0.105, y - 0.22), (x + 0.15, y + 0.23)], color="ink",
           width=1.1)
    c.segment((x - 0.137, y + 0.1), (x + 0.137, y + 0.1), color="ink", width=0.7)


def flask(c, x, y):
    c.polygon([(x - 0.145, y - 0.08), (x + 0.145, y - 0.08), (x + 0.22, y - 0.22), (x - 0.22, y - 0.22)],
              fill=tint("accent", 0.4), color=None)
    c.path([(x - 0.06, y + 0.26), (x - 0.06, y + 0.08), (x - 0.22, y - 0.22), (x + 0.22, y - 0.22), (x + 0.06, y + 0.08),
            (x + 0.06, y + 0.26)], color="ink", width=1.1)
    c.segment((x - 0.09, y + 0.26), (x + 0.09, y + 0.26), color="ink", width=1.1)


def jaw(c, x, y):
    c.spline([(x - 0.3, y + 0.02), (x - 0.02, y + 0.02), (x + 0.06, y + 0.14), (x + 0.12, y + 0.08), (x + 0.08, y - 0.1),
              (x - 0.06, y - 0.18), (x - 0.3, y - 0.13)], color="ink", width=0.9, closed=True, fill=OLD)
    for k in range(3):
        a = x - 0.28 + 0.085 * k
        c.polygon([(a, y + 0.015), (a + 0.065, y + 0.015), (a + 0.032, y + 0.09)], fill="white", color="ink", width=0.5)
    c.spline(oval(x + 0.2, y + 0.05, 0.065, 0.045, 20), closed=True, fill="accent", color="ink", width=0.7)
    c.spline(oval(x + 0.22, y + 0.16, 0.06, 0.042, -10), closed=True, fill=tint("accent", 0.5), color="ink", width=0.7)


def eye(c, x, y):
    cup(c, x, y, 0.25, 50, thick=0.2)
    c.path([(x - 0.19, y + 0.16), (x - 0.1, y + 0.235), (x, y + 0.25), (x + 0.1, y + 0.235), (x + 0.19, y + 0.16)],
           color="ink", width=0.8)
    c.circle((x, y + 0.09), 0.095, fill=tint("ink", 0.88), color="ink", width=0.8)


TOP, LOW = 2.72, 0.98
STOPS = [(0.72, TOP, copy, ["A copy", "by mistake"]), (2.0, TOP, fates, ["The second", "copy"]),
         (3.28, TOP, fish, ["A lost", "switch"]), (4.56, TOP, milk, ["One protein,", "many places"]),
         (0.95, LOW, flask, ["A copy beside", "a new switch"]), (2.65, LOW, jaw, ["Old parts,", "new effects"]),
         (4.35, LOW, eye, ["An eye in", "small steps"])]


@figure("e1-14-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing. Stop 1, a copy by mistake: one coloured box"
            " and two coloured boxes. Stop 2, the second copy: one box with three arrows. Stop 3, a lost switch: a small"
            " fish. Stop 4, one protein, many places: a glass of milk. Stop 5, a copy beside a new switch: a flask. Stop"
            " 6, old parts, new effects: a jaw. Stop 7, an eye in small steps: an eye with a lens.")
def chapter_map(c):
    c.view(0, W, 0, H)
    c.path([(0.15, TOP), (5.25, TOP), (5.25, 1.72), (0.15, 1.72), (0.15, LOW), (0.3, LOW)], color="muted", width=1.1)
    c.path([(0.3, LOW), (5.1, LOW)], color="muted", width=1.1, arrow="->")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.14, [f"{k + 1}~~{title[0]}", title[1]])
