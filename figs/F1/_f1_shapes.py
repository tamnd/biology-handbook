"""Small drawings shared by the figures of F1. The unit of the canvas is one inch, and the axes are equal."""

from math import cos, radians, sin

LANDS = [[(-0.3, 0.3), (-0.05, 0.38), (0.0, 0.2), (-0.12, 0.08), (-0.22, 0.12), (-0.36, 0.14)],
         [(-0.12, 0.02), (0.05, -0.04), (0.02, -0.2), (-0.07, -0.38), (-0.12, -0.18)],
         [(0.16, 0.26), (0.32, 0.24), (0.4, 0.05), (0.33, -0.14), (0.26, -0.24), (0.2, -0.02), (0.13, 0.08)]]


def turn(x, y, ang, pts):
    """The points turned by ang degrees and moved to (x, y)."""
    a = radians(ang)
    return [(x + u * cos(a) - v * sin(a), y + u * sin(a) + v * cos(a)) for u, v in pts]


def leaf(c, x, y, ang, size=0.12, color="ink", fill="light"):
    """A leaf whose stalk is at (x, y) and that points along ang."""
    s = size
    c.path(turn(x, y, ang, [(0, 0), (0.25 * s, 0.17 * s), (0.55 * s, 0.2 * s), (0.85 * s, 0.1 * s), (s, 0),
                            (0.85 * s, -0.1 * s), (0.55 * s, -0.2 * s), (0.25 * s, -0.17 * s)]),
           closed=True, fill=fill, color=color, width=0.6)


def tree(c, x, y, h, fill="light"):
    """A tree of height h that stands at (x, y)."""
    c.segment((x, y), (x, y + 0.5 * h), width=1.1)
    c.segment((x, y + 0.3 * h), (x + 0.12 * h, y + 0.45 * h), width=0.8)
    k = [(-0.3, 0.5), (-0.33, 0.68), (-0.2, 0.82), (-0.1, 0.96), (0.08, 1.0), (0.2, 0.86), (0.33, 0.72), (0.3, 0.52),
         (0.14, 0.42), (0.0, 0.46), (-0.14, 0.41)]
    c.spline([(x + a * h, y + b * h) for a, b in k], closed=True, fill=fill, width=0.9)


def cell(c, x, y, r=0.17):
    """An animal cell with its nucleus."""
    c.circle((x, y), r, fill="light", width=1.0)
    c.circle((x + 0.24 * r, y - 0.18 * r), 0.35 * r, fill="white", width=0.8)


def person(c, x, y, h, fill="light"):
    """A standing person of height h, with the feet at (x, y)."""
    s = h / 0.78
    c.circle((x, y + 0.69 * s), 0.09 * s, fill=fill, width=1.0)
    c.rounded_rect(x - 0.11 * s, y + 0.28 * s, x + 0.11 * s, y + 0.58 * s, 0.06 * s, fill=fill, width=1.0)
    for k in (-1, 1):
        c.segment((x + 0.15 * s * k, y + 0.54 * s), (x + 0.18 * s * k, y + 0.28 * s), width=1.0)
        c.segment((x + 0.05 * s * k, y + 0.28 * s), (x + 0.06 * s * k, y), width=1.0)


def earth(c, x, y, r=0.47):
    """The Earth with three lands."""
    k = r / 0.47
    c.circle((x, y), r, fill="white", width=1.0)
    for land in LANDS:
        c.spline([(x + a * k, y + b * k) for a, b in land], closed=True, fill="light", color="muted", width=0.7)


def rod(c, x, y, length, wide, ang=0, fill="light", width=1.0, color="ink"):
    """A rod with round ends, such as a bacterium, centred at (x, y)."""
    r, k = wide / 2, length / 2 - wide / 2
    pts = [(k + r * cos(radians(t)), r * sin(radians(t))) for t in range(-90, 91, 6)]
    pts += [(-k + r * cos(radians(t)), r * sin(radians(t))) for t in range(90, 271, 6)]
    c.path(turn(x, y, ang, pts), closed=True, fill=fill, width=width, color=color)
