"""L1, Chapter 4, fig:l1-04-chapter-map. The path of the chapter in seven stops. Not to scale."""

import random

from _l1_04 import CODE, bend, box, fox, oval, pine, shrub_leaves, w, whole, words  # noqa: F401
from bhb.figlib import figure, tint


def shrub(c, x, y):
    for p, q in ((-0.55, -0.75), (-0.35, 0.1), (0.5, -0.1), (0.62, 0.72)):
        c.segment((x + p, y - 0.4), (x + q, y + 0.35), color="ink", width=1.4)
    shrub_leaves(c, x - 0.95, x + 0.95, y + 0.2, y + 0.95, random.Random(3), step=0.17, size=0.12, edge=0.2, width=0.3)
    c.segment((x - 1.0, y - 0.4), (x + 1.0, y - 0.4), color="ink", width=0.9)
    s, u, v = 0.27, x + 0.0, y - 0.38
    beak = bend((1.3, 0.8), (1.86, 0.62), (1.84, 0.0), 6) + bend((1.84, 0.0), (1.68, 0.44), (1.24, 0.6), 6)
    c.polygon([(u + s * a, v + s * b) for a, b in beak], fill="ink", color="ink", width=0.5)
    whole(c, u, v, s, [[(-0.75, 1.0), (-2.2, 1.6), (-2.2, 1.35), (-0.75, 0.75)],
                       [(-0.98, 0.95), (-0.3, 1.28), (0.5, 1.14), (0.86, 0.75), (0.4, 0.44), (-0.6, 0.5)],
                       oval(0.98, 0.86, 0.36, 0.32, 0, 12)], tint("ink", 0.5), width=0.6)
    for q in (0.0, 0.3):
        c.segment((u + s * q, v + 0.12), (u + s * q, v), color="ink", width=1.0)


def job(c, x, y):
    fox(c, x - 0.45, y - 0.4, 0.62, width=0.6)
    ends = [oval(0.46, -0.24, 0.1, 0.09, 0, 10), oval(0.5, -0.37, 0.1, 0.09, 0, 10), oval(1.04, -0.06, 0.1, 0.09, 0, 10),
            oval(1.08, -0.19, 0.1, 0.09, 0, 10), [(0.48, -0.25), (1.03, -0.07), (1.06, -0.18), (0.51, -0.36)]]
    whole(c, x, y, 1.0, ends, "white", width=0.6)


def axes(c, x, y):
    c.arrow((x - 0.75, y - 0.4), (x + 0.85, y - 0.4), color="ink", width=1.0)
    c.arrow((x - 0.75, y - 0.4), (x - 0.75, y + 0.85), color="ink", width=1.0)
    c.spline(oval(x + 0.0, y + 0.2, 0.55, 0.32, 25), color="ink", width=1.0, closed=True, fill=tint("accent", 0.6))


def ovals(c, x, y):
    c.spline(oval(x, y + 0.2, 0.9, 0.55, 0), color="ink", width=1.0, closed=True, fill=tint("accent", 0.85))
    c.spline(oval(x - 0.25, y + 0.12, 0.42, 0.3, 0), color="ink", width=1.0, closed=True, fill=tint("accent", 0.4))


def tree(c, x, y):
    pine(c, x, y - 0.4, 0.5, width=0.6)
    c.segment((x - 0.7, y - 0.4), (x + 0.7, y - 0.4), color="ink", width=0.9)


SHORE = [(-0.6, -0.3), (-0.2, -0.42), (0.35, -0.36), (0.62, -0.02), (0.55, 0.42), (0.1, 0.66), (-0.4, 0.5), (-0.66, 0.1)]


def dots(c, x, y):
    for u in (-0.85, 0.85):
        c.spline([(x + u + a, y + 0.15 + b) for a, b in SHORE], color="ink", width=1.0, closed=True, fill="white")
    c.spline([(x + 0.85 + 0.62 * a - 0.05, y + 0.2 + 0.6 * b) for a, b in SHORE], color=None, closed=True,
             fill=tint("accent", 0.45))
    for u, v in ((-1.1, 0.35), (-0.7, 0.1), (-0.85, 0.5)):
        c.circle((x + u, y + v), 0.08, fill="ink", color=None)
    c.arrow((x - 0.18, y + 0.2), (x + 0.13, y + 0.2), color="ink", width=1.0)


def looker(c, x, y):
    lid = bend((-1.05, 0.2), (-0.5, 0.85), (0.1, 0.2), 8) + bend((0.1, 0.2), (-0.5, -0.45), (-1.05, 0.2), 8)
    c.polygon([(x + a, y + b) for a, b in lid], fill="white", color="ink", width=1.1)
    c.circle((x - 0.48, y + 0.2), 0.25, fill=tint("accent", 0.45), color="ink", width=0.8)
    c.circle((x - 0.48, y + 0.2), 0.11, fill="ink", color=None)
    for u, v in ((0.45, 0.5), (0.62, 0.25), (0.42, 0.02), (0.8, 0.52), (0.85, 0.02), (1.05, 0.28)):
        c.circle((x + u, y + v), 0.08, fill="ink", color=None)


TOP = [(1.2, shrub, ["An address"]), (3.75, job, ["A job"]), (6.3, axes, ["A space", "with axes"]),
       (8.85, ovals, ["Neighbours"])]
LOW = [(1.8, tree, ["A pine far", "from home"]), (5.0, dots, ["From dots", "to a map"]),
       (8.2, looker, ["Where people", "looked"])]


@figure("l1-04-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. Top row: a bird under a shrub, titled an address; a fox beside a large"
            " bone, titled a job; a square with two axes and an oval inside, titled a space with axes; a large oval with a"
            " smaller oval inside it, titled neighbours. Bottom row: a pine tree, titled a pine far from home; dots on an"
            " island and a shaded part, titled from dots to a map; an eye beside dots, titled where people looked.")
def chapter_map(c):
    c.view(0, 10.2, -0.95, 4.95)
    for y, stops in ((3.0, TOP), (0.0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.75)
            words(c, x, y - 0.32, *title, step=0.38)
