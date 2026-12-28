"""C1, Chapter 2, fig:frog-egg-strip. One frog egg cut into more and more cells, all the same size."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

R = 600.0           # radius of the egg, micrometres (diameter about 1.2 mm, milo2015)
DARK = tint("ink", 0.5)
PALE = tint("energy", 0.82)


def cut(c, turn, y0, y1):
    """The line of an upright cut through the axis of the ball, seen from the side: an arc from pole to pole that
    stands `turn` radians away from the middle of the view, between the heights y0 and y1."""
    ys = np.linspace(y0, y1, 40)
    c.path([(np.sin(turn) * np.sqrt(max(R * R - y * y, 0)), y) for y in ys], color="ink", width=0.8)


def ball(c, n):
    """A frog egg of radius R drawn with n cells. The top half is dark, the bottom pale."""
    c.circle((0, 0), R, fill=PALE, color="ink", width=1.1)
    cap = [(R * np.cos(a), R * np.sin(a)) for a in np.linspace(0, np.pi, 40)]
    c.polygon(cap, color=None, fill=DARK, opacity=0.8)
    if n == 2:                                  # the first cut, upright
        cut(c, 0.3, -R, R)
    elif n in (4, 8):                           # the second cut, upright too, at a right angle to the first
        cut(c, 0.6, -R, R)
        cut(c, 0.6 - np.pi / 2, -R, R)
        if n == 8:                              # the third cut, level, above the middle: small cells on top
            y = 0.25 * R
            h = np.sqrt(R * R - y * y)
            c.path([(h * np.sin(t), y - 0.1 * R * np.cos(t)) for t in np.linspace(-np.pi / 2, np.pi / 2, 40)],
                   color="ink", width=0.8)
    elif n > 100:                               # about 4,096 cells: a fine grain, like sand
        rng = np.random.default_rng(7)
        for _ in range(900):
            rr = R * np.sqrt(rng.uniform(0, 1))
            th = rng.uniform(0, 2 * np.pi)
            c.point((rr * np.cos(th), rr * np.sin(th)), color="ink", r=0.35)
    c.circle((0, 0), R, color="ink", width=1.1)


@figure("c1-02-frog-egg-strip", size=(FULL, 1.6), panels=5,
        alt="Five balls of the same size at one scale, with a bar of 1 millimetre. The first is one cell. The "
            "others are cut into 2, 4, 8 and then 4,096 cells, so the last one looks like fine sand.")
def frog_egg_strip(a, b, cc, d, e):
    assert 2 ** 12 == 4096
    for panel, n in zip((a, b, cc, d, e), (1, 2, 4, 8, 4096)):
        panel.view(-650, 650, -1050, 620)
        ball(panel, n)
    a.caption = "1 cell"
    b.caption = "2 cells"
    cc.caption = "4 cells"
    d.caption = "8 cells"
    e.caption = "4,096 cells"
    bio.scale_bar(a, (-500, -R - 130), 1000)
