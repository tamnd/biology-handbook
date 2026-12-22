"""C1, Chapter 2, fig:frog-egg-strip. One frog egg cut into more and more cells, all the same size."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

R = 600.0           # radius of the egg, micrometres (diameter about 1.2 mm, milo2015)
DARK = tint("ink", 0.5)
PALE = tint("energy", 0.82)


def ball(c, n):
    """A frog egg of radius R drawn with n cells. The top half is dark, the bottom pale."""
    c.circle((0, 0), R, fill=PALE, color="ink", width=1.1)
    cap = [(R * np.cos(a), R * np.sin(a)) for a in np.linspace(0, np.pi, 40)]
    c.polygon(cap, color=None, fill=DARK, opacity=0.8)
    c.circle((0, 0), R, color="ink", width=1.1)
    if n == 1:
        return
    if n < 100:
        cols = {2: 2, 4: 2, 8: 4}[n]
        ymid = 0.18 * R if n == 8 else 0.0      # the cut above the middle, so the top cells are smaller
        for i in range(1, cols):                # cuts up and down
            x = -R + 2 * R * i / cols
            h = np.sqrt(max(R * R - x * x, 0))
            c.path([(x, -h), (x, h)], color="ink", width=0.7)
        if n >= 4:                              # one cut across
            h = np.sqrt(max(R * R - ymid * ymid, 0))
            c.path([(-h, ymid), (h, ymid)], color="ink", width=0.7)
    else:                                       # about 4,096 cells: a fine grain, like sand
        rng = np.random.default_rng(7)
        for _ in range(900):
            rr = R * np.sqrt(rng.uniform(0, 1))
            th = rng.uniform(0, 2 * np.pi)
            c.point((rr * np.cos(th), rr * np.sin(th)), color="ink", r=0.35)


@figure("c1-02-frog-egg-strip", size=(FULL, 1.7), panels=5,
        alt="Five balls of the same size at one scale, with a bar of 1 millimetre. The first is one cell. The "
            "others are cut into 2, 4, 8 and then 4,096 cells, so the last one looks like fine sand.")
def frog_egg_strip(a, b, cc, d, e):
    assert 2 ** 12 == 4096
    for panel, n in zip((a, b, cc, d, e), (1, 2, 4, 8, 4096)):
        ball(panel, n)
    a.caption = "1 cell"
    b.caption = "2 cells"
    cc.caption = "4 cells"
    d.caption = "8 cells"
    e.caption = "4,096 cells"
    bio.scale_bar(a, (-R, -R - 90), 1000)
