"""C1, Chapter 2, fig:cube-strip. One cube cut into eight and then sixty-four. Lengths in micrometres."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, KEY  # noqa: F401

DEPTH = np.array([0.45, 0.45])


def small_cube(c, corner, edge, faces):
    """One small cube with its lower, front, left corner at `corner`. `faces` names the cut faces to colour."""
    p = np.asarray(corner, float)
    dv = DEPTH * edge
    x = np.array([edge, 0.0])
    y = np.array([0.0, edge])
    panels = {
        "front": [p, p + x, p + x + y, p + y],
        "top": [p + y, p + x + y, p + x + y + dv, p + y + dv],
        "right": [p + x, p + x + dv, p + x + y + dv, p + x + y],
    }
    for name, pts in panels.items():
        fill = tint(KEY, 0.7) if name in faces else "white"
        c.polygon(pts, color="muted", width=0.5, fill=fill)


def block(c, origin, edge, n, gap):
    """A cube of the edge `edge` cut into n by n by n cubes, the pieces moved `gap` apart; cut faces coloured."""
    o = np.asarray(origin, float)
    s = edge / n
    cells = [(i, j, k) for i in range(n) for j in range(n) for k in range(n)]
    for i, j, k in sorted(cells, key=lambda t: (-t[2], t[1], t[0])):
        corner = o + (i * (s + gap)) * np.array([1.0, 0.0]) + (j * (s + gap)) * np.array([0.0, 1.0]) \
            + k * (s + gap) * DEPTH
        faces = set()
        if n > 1:
            if j < n - 1:
                faces.add("top")        # a cut above
            if i < n - 1:
                faces.add("right")      # a cut to the right
            if k > 0:
                faces.add("front")      # a cut in front
        small_cube(c, corner, s, faces)


@figure("c1-02-cube-strip", size=(FULL, 2.25), panels=3,
        alt="Three panels at one scale. First, one cube with an edge of 40 micrometres. Second, the same cube "
            "cut into 8 cubes of 20 micrometres, drawn a little apart. Third, 64 cubes of 10 micrometres. The "
            "total surface is printed below each: 9,600, 19,200 and 38,400 square micrometres. The total "
            "volume is 64,000 cubic micrometres each time.")
def cube_strip(a, b, c):
    assert 6 * 40 ** 2 == 9600 and 8 * 6 * 20 ** 2 == 19200 and 64 * 6 * 10 ** 2 == 38400
    assert 40 ** 3 == 8 * 20 ** 3 == 64 * 10 ** 3 == 64000
    for p in (a, b, c):
        p.view(-2, 78, -17, 77)
    block(a, (9, 6), 40, 1, 0)
    bio.scale_bar(a, (0, -5), 20)
    a.caption = r"$S = 9600\ \mu\mathrm{m}^2$"
    block(b, (4, 3), 40, 2, 6)
    b.label((38, -10), r"V = 64000\ \mu\mathrm{m}^3 \ \mathrm{in\ each}", pos="center", size="footnotesize")
    b.caption = r"$S = 19200\ \mu\mathrm{m}^2$"
    block(c, (0, 0), 40, 4, 4)
    c.caption = r"$S = 38400\ \mu\mathrm{m}^2$"
