"""B1, Chapter 4, fig:b1-04-stalk (section 2). Does the stalk of Caulobacter take up a phosphate compound without its cell? Four steps."""

import numpy as np

from _b1_04 import CODE, GREY, SHADE, curve, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.75
A, B = 1.28, 0.54
GLOW = "signal"


def body(c, x, y=0.0):
    c.polygon(rod([(x, y + 0.02), (x + 0.36, y + 0.09), (x + 0.72, y + 0.02)], 0.29), fill=SHADE, color="ink", width=1.1)


def stalk(c, x0, x1, y=0.0, fill="white", wide=0.10):
    p = curve([(x0, y), ((2 * x0 + x1) / 3, y + 0.025), ((x0 + 2 * x1) / 3, y - 0.025), (x1, y)], 100)
    c.polygon(rod(p[::9], wide), fill=fill, color="ink", width=0.9)
    return p


def bright(c, x, y, r=0.05):
    """A glowing molecule of the dye: a filled ring with short rays."""
    for t in np.radians(range(0, 360, 60)):
        c.path([(x + r * np.cos(t), y + r * np.sin(t)), (x + 1.65 * r * np.cos(t), y + 1.65 * r * np.sin(t))], color=GLOW, width=0.7)
    c.circle((x, y), r, fill=GLOW, color=None)


def dark(c, x, y, a=0.0):
    """The dark molecule: a grey ring with two phosphate groups."""
    d = np.array([np.cos(a), np.sin(a)])
    for s in (1, -1):
        c.path([np.array([x, y]) + s * d * 0.05, np.array([x, y]) + s * d * 0.10], color="ink", width=0.8)
        c.circle(np.array([x, y]) + s * d * 0.125, 0.034, fill="white", color="ink", width=0.8)
    c.circle((x, y), 0.055, fill=GREY, color="ink", width=0.7)


@figure("b1-04-stalk", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: a curved cell with a long stalk. Panel b: the cell body and the stalk lie apart, cut off. Panel c: a stalk among "
            "dark molecules, each a grey ring with two small white rings; the stalk holds bright dots, marked glows. Panel d: a stalk among bright dots outside; "
            "the stalk stays empty, marked stays dark.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-A, A, -B, B)
    stalk(a, -0.42, 1.16)
    body(a, -1.12)
    a.caption = "a cell with a long stalk"
    body(b, -1.18, 0.0)
    stalk(b, -0.10, 1.22)
    for m in (1, -1):
        b.path([(-0.37, m * 0.16), (-0.21, -m * 0.16)], color="accent", width=1.4)
    b.caption = "a blender cuts the stalk off"
    p = stalk(d, -0.95, 0.95, -0.12, tint(GLOW, 0.72))
    for k in (8, 25, 42, 59, 76, 93):
        bright(d, *p[k], 0.024)
    for k, x in enumerate(np.linspace(-1.0, 1.0, 7)):
        dark(d, x, 0.12 if k % 2 else -0.37, 0.4 * (-1) ** (k // 2))
    say(d, 0, 0.40, "glows")
    d.caption = "dark dye with two phosphates"
    stalk(e, -0.95, 0.95, -0.12)
    for k, x in enumerate(np.linspace(-1.0, 1.0, 7)):
        bright(e, x, 0.09 if k % 2 else -0.34, 0.042)
    say(e, 0, 0.40, "stays dark")
    e.caption = "the control: finished dye"
