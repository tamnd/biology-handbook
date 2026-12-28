"""C1, Chapter 2, fig:same-shape. Double every length: the skin grows as the square, the inside as the cube."""

import numpy as np

from _c1_kit import Part, inches
from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, MEMBRANE, LIVING, KEY  # noqa: F401

DEPTH = np.array([0.4, 0.4])


def blob(c, centre, scale):
    """A bumpy closed outline about `centre`, every length times `scale`. Return the outline points."""
    centre = np.asarray(centre, float)
    a = np.linspace(0, 2 * np.pi, 220, endpoint=False)
    r = scale * (6.0 + 0.9 * np.sin(3 * a) + 0.6 * np.cos(5 * a + 0.7))
    pts = centre + np.stack([r * np.cos(a), r * np.sin(a)], axis=1)
    c.spline(pts, color=MEMBRANE, width=1.1, closed=True, fill=tint(LIVING, 0.9))
    return pts


def patch(c, lower_left, side, nx, ny):
    """A grid of nx by ny squares of the given side, the skin patch, in the membrane colour."""
    o = np.asarray(lower_left, float)
    for i in range(nx):
        for j in range(ny):
            p = o + np.array([i * side, j * side])
            c.polygon([p, p + [side, 0], p + [side, side], p + [0, side]],
                      color=MEMBRANE, width=0.8, fill=tint(MEMBRANE, 0.75))


def block(c, origin, edge, n):
    """An oblique cube of the inside, n by n by n small cubes of the size edge/n, in the living colour."""
    o = np.asarray(origin, float)
    s = edge / n
    # three visible faces of the whole block with inner grid lines
    front = [o, o + [edge, 0], o + [edge, edge], o + [0, edge]]
    c.polygon(front, color=LIVING, width=0.9, fill=tint(LIVING, 0.8))
    top = [o + [0, edge], o + [edge, edge], o + [edge, edge] + DEPTH * edge, o + [0, edge] + DEPTH * edge]
    right = [o + [edge, 0], o + [edge, 0] + DEPTH * edge, o + [edge, edge] + DEPTH * edge, o + [edge, edge]]
    for face in (top, right):
        c.polygon(face, color=LIVING, width=0.9, fill=tint(LIVING, 0.86))
    for i in range(1, n):
        c.segment(o + [i * s, 0], o + [i * s, edge], color=LIVING, width=0.4)
        c.segment(o + [0, i * s], o + [edge, i * s], color=LIVING, width=0.4)


@figure("c1-02-same-shape", size=(4.25, 2.4),
        alt="An irregular cell with bumps, and beside it the same outline twice as long. One small square "
            "patch on the skin becomes four patches. One small cube of the inside becomes eight cubes.")
def same_shape(c):
    assert 2 ** 2 == 4 and 2 ** 3 == 8
    inches(c, 4.25, 2.4)
    s = 0.07                                    # inches for one unit of the small cell
    small, big = Part(c, (0.62, 1.14), s), Part(c, (3.06, 1.14), s)
    blob(small, (0, 0), 1.0)
    blob(big, (0, 0), 2.0)
    patch(small, (-1.4, 1.7), 1.8, 1, 1)
    patch(big, (-2.8, 3.4), 1.8, 2, 2)
    block(small, (-2.2, -4.2), 2.6, 1)
    block(big, (-4.4, -8.4), 5.2, 2)
    c.arrow((1.3, 1.14), (1.92, 1.14), color=KEY, width=1.2, label=r"k = 2", pos="above")
    c.text((0.0, 2.12), "skin: 4 times", pos="right", color=MEMBRANE)
    c.path([(0.86, 2.1), (3.06 - 2.9 * s, 1.14 + 5.8 * s)], color=MEMBRANE, width=0.6)
    c.text((0.0, 0.12), "inside: 8 times", pos="right", color=LIVING)
    c.path([(0.95, 0.14), (3.06 - 4.5 * s, 1.14 - 7.4 * s)], color=LIVING, width=0.6)
