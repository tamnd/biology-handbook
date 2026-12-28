"""E1, Chapter 14, fig:e1-14-jaw-to-ear (06). Two bones of the jaw joint become two bones of the ear.

Sketches of the back of a skull with its lower jaw, seen from the left side of the animal, in one plan. The coloured
bones are the articular (below) and the quadrate (above); in the last panel they are the hammer and the anvil."""

from _e1_14 import CODE, oval, w  # noqa: F401
from bhb.figlib import figure, tint

SKULL = tint("ink", 0.9)
JAW = tint("ink", 0.72)
LOWER, UPPER = "accent", tint("accent", 0.5)


def skull(c, socket=False):
    pts = [(0.0, 0.92), (0.4, 0.9), (0.9, 0.98), (1.3, 0.94), (1.55, 0.9), (1.8, 0.93), (2.05, 0.95), (2.3, 1.1), (2.42, 1.5)]
    c.spline(pts + [(2.3, 1.72), (1.6, 1.8), (0.8, 1.7), (0.0, 1.5)], color=None, closed=False, fill=SKULL)
    c.spline(pts, color="ink", width=1.0)
    c.path([(0.0, 1.5), (0.0, 0.92)], color=None)
    for k in range(5):
        x = 0.1 + 0.17 * k
        c.polygon([(x, 0.93), (x + 0.12, 0.93), (x + 0.06, 0.8)], fill="white", color="ink", width=0.6)
    c.circle((1.0, 1.42), 0.22, fill="white", color="ink", width=0.9)


def dentary(c, reach):
    """The tooth-bearing bone of the lower jaw. `reach` says whether its end meets the skull."""
    if reach:
        pts = [(0.0, 0.62), (0.9, 0.62), (1.15, 0.72), (1.3, 0.86), (1.42, 0.82), (1.55, 0.74), (1.66, 0.84), (1.76, 0.86),
               (1.8, 0.76), (1.68, 0.56), (1.5, 0.36), (1.2, 0.26), (0.6, 0.27), (0.0, 0.33)]
    else:
        pts = [(0.0, 0.62), (0.9, 0.62), (1.12, 0.74), (1.25, 0.8), (1.36, 0.7), (1.42, 0.52), (1.32, 0.34), (1.1, 0.27),
               (0.6, 0.27), (0.0, 0.33)]
    c.spline(pts, color="ink", width=1.0, closed=False, fill=JAW)
    for k in range(5):
        x = 0.02 + 0.17 * k
        c.polygon([(x, 0.61), (x + 0.12, 0.61), (x + 0.06, 0.75)], fill="white", color="ink", width=0.6)


@figure("e1-14-jaw-to-ear", size=(w(1), 3.55), panels=4, cols=2, aspect="equal",
        alt="Four panels, each with the back of a skull and a lower jaw seen from the side. The two bones of the old"
            " joint are coloured in all four. Panel a, old joint: the lower jaw has several bones, and the two coloured"
            " bones form the joint. Panel b, two joints: the tooth-bearing bone has reached the skull and makes a second"
            " joint in front of the old one; the coloured bones are smaller. Panel c, only tied: the coloured bones have"
            " left the jaw joint and are tied to the jaw by a thin rod. Panel d, in the ear: the coloured bones are tiny"
            " and lie behind the new joint, in the ear.")
def jaws(a, b, c, d):
    for one in (a, b, c, d):
        one.view(0, 2.55, 0.02, 1.5)
        skull(one)
    a.spline([(1.2, 0.62), (1.55, 0.66), (1.85, 0.6), (1.95, 0.46), (1.7, 0.33), (1.2, 0.29)], closed=True, fill="white",
             color="ink", width=0.9)
    a.path([(1.4, 0.45), (1.62, 0.48), (1.85, 0.47)], color="ink", width=0.7)
    dentary(a, False)
    a.spline([(1.78, 0.64), (1.92, 0.74), (2.12, 0.72), (2.18, 0.58), (2.02, 0.45), (1.84, 0.48)], closed=True, fill=LOWER,
             color="ink", width=0.9)
    a.spline([(1.84, 0.97), (2.1, 1.02), (2.18, 0.9), (2.08, 0.76), (1.94, 0.77), (1.86, 0.86)], closed=True, fill=UPPER,
             color="ink", width=0.9)
    a.caption = "the old joint"

    dentary(b, True)
    b.path([(1.35, 0.42), (1.6, 0.5), (1.92, 0.62)], color="ink", width=2.2)
    b.spline(oval(2.0, 0.68, 0.12, 0.085, 20), closed=True, fill=LOWER, color="ink", width=0.9)
    b.spline(oval(2.05, 0.86, 0.11, 0.085, -10), closed=True, fill=UPPER, color="ink", width=0.9)
    b.text((1.62, 1.08), "new")
    b.text((2.32, 0.6), "old", color="accent")
    b.caption = "two joints side by side"

    dentary(c, True)
    c.path([(0.75, 0.4), (1.1, 0.4), (1.5, 0.45), (1.8, 0.55), (2.02, 0.66)], color="ink", width=2.0)
    c.spline(oval(2.09, 0.69, 0.085, 0.065, 20), closed=True, fill=LOWER, color="ink", width=0.9)
    c.spline(oval(2.12, 0.83, 0.075, 0.06, -10), closed=True, fill=UPPER, color="ink", width=0.9)
    c.text((2.05, 0.4), "a rod", pos="center")
    c.caption = "only tied to the jaw"

    dentary(d, True)
    d.circle((2.12, 1.12), 0.2, fill="white", color="ink", width=0.9)
    d.spline(oval(2.06, 1.09, 0.06, 0.045, 60), closed=True, fill=LOWER, color="ink", width=0.8)
    d.spline(oval(2.17, 1.14, 0.055, 0.042, -20), closed=True, fill=UPPER, color="ink", width=0.8)
    d.text((2.18, 0.72), "the ear", pos="center", color="accent")
    d.caption = "in the ear"
