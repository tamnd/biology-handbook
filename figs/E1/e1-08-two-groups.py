"""E1, Chapter 8, fig:e1-08-two-groups (05-compare-species.md). Ten species of beetle as ten points and as the tips of
their tree. All numbers are made up."""

from _e1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

PANELS = 2
W, H = 2.55, 2.55
PALE = [(0.45, 2.1), (0.6, 1.4), (0.75, 2.5), (0.9, 1.6), (0.68, 1.95)]
DARK = [(2.1, 7.7), (2.25, 8.5), (2.42, 7.4), (2.58, 8.2), (2.32, 7.95)]


def scatter(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 3), (0, 10), box=(0.4, 0.52, 2.45, 2.15))
    f.axes("", "", xticks=range(4), yticks=range(0, 11, 2), over=(0.08, 0.08))
    c.text((0.1, 2.4), "darkness of the shell", pos="right")
    c.text((1.42, 0.14), "\\strut rain (metres in a year)")
    for p in PALE:
        c.point(f(*p), r=2.6, color="ink", hollow=True)
    for p in DARK:
        c.point(f(*p), r=2.6, color="accent")
    c.caption = "ten points"


def bundle(c, x0, y0, colour, hollow):
    """The tree of five species with its first split at (x0 + the middle, y0), and the tips at 2.15."""
    t = [x0 + 0.24 * k for k in range(5)]
    top = 2.15

    def fork(a, b, y, ya=top, yb=top):
        c.path([(a, ya), (a, y), (b, y), (b, yb)], color=colour, width=1.2)
        return (a + b) / 2
    ab = fork(t[0], t[1], 1.85)
    de = fork(t[3], t[4], 1.8)
    cde = fork(t[2], de, 1.6, top, 1.8)
    m = fork(ab, cde, y0, 1.85, 1.6)
    for x in t:
        c.point((x, top), r=2.6, color=colour, hollow=hollow)
    return m


def tree(c):
    c.view(0, W, 0, H)
    y0 = 1.36
    a = bundle(c, 0.18, y0, "ink", True)
    b = bundle(c, 1.42, y0, "accent", False)
    c.path([(a, y0), (a, 0.62), ((a + b) / 2, 0.62)], color="ink", width=1.2)
    c.path([((a + b) / 2, 0.62), (b, 0.62), (b, 0.98)], color="ink", width=1.2)
    c.path([(b, 0.98), (b, y0)], color="accent", width=1.2)
    c.path([((a + b) / 2, 0.62), ((a + b) / 2, 0.4)], color="ink", width=1.2)
    c.segment((b - 0.09, 0.98), (b + 0.09, 0.98), color="accent", width=2.8)
    c.text((b - 0.14, 1.06), "\\strut dark shell", pos="left")
    c.text((b - 0.14, 0.88), "\\strut arose once here", pos="left")
    c.text((0.66, 2.38), "dry forest")
    c.text((1.9, 2.38), "wet forest")
    c.caption = "one tree, one origin"


@figure("e1-08-two-groups", size=(w(1), 2.95), panels=PANELS, cols=2,
        alt="Left: ten species of beetle in two clusters, pale with little rain and dark with much rain, with no slope"
            " inside a cluster. Right: their tree has two bundles, and the dark shell arose once, on the line to one"
            " bundle.")
def two_groups(a, b):
    scatter(a)
    tree(b)
