"""E1, Chapter 16, fig:e1-16-resistance-strip (01-drugs-that-stop-working.md). Four steps by which a population of
bacteria becomes resistant. The numbers are made up."""

from _e1_16 import CODE, cross, rod, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-16-resistance

W, H = 2.5, 1.22
FIRST = 8                                        # the place of the one resistant rod of panel (a)
TILT = [12, -18, 4, 25, -8, 16, -24, 0]


def rods(c, full, there=range(24), killed=()):
    """Twenty-four places in three rows of eight."""
    c.view(0, W, 0, H)
    for k in range(24):
        x, y = 0.2 + 0.3 * (k % 8), 1.06 - 0.27 * (k // 8)
        if k in there or k in killed:
            rod(c, x, y, 0.21, TILT[(3 * k) % 8], full=k in full)
        if k in killed:
            cross(c, x, y, 0.1)


@figure("e1-16-resistance-strip", size=(w(1), 3.2), panels=PANELS, cols=2,
        alt="Four panels of 24 rod-shaped bacteria. First 1 filled and 23 open; then 20 of the open ones crossed out;"
            " then 8 filled and 16 open; then 22 filled and 2 open. Filled is resistant, open is not, a cross means"
            " killed.")
def strip(a, b, d, e):
    rods(a, {FIRST})
    a.caption = "before the drug"
    rods(b, {FIRST}, there={FIRST, 3, 13, 22}, killed=set(range(24)) - {FIRST, 3, 13, 22})
    b.caption = "the drug kills"
    rods(d, {0, 1, 8, 9, 10, 16, 17, 2})
    d.caption = "the rest divide"
    rods(e, set(range(24)) - {13, 22})
    e.caption = "after more courses"
    rod(a, 0.2, 0.12, 0.21, full=True)
    a.text((0.36, 0.12), "\\strut resistant", pos="right")
    rod(a, 1.3, 0.12, 0.21)
    a.text((1.46, 0.12), "\\strut not resistant", pos="right")
    rod(b, 0.2, 0.12, 0.21)
    cross(b, 0.2, 0.12, 0.1)
    b.text((0.36, 0.12), "\\strut killed by the drug", pos="right")
