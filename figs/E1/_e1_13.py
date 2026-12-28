"""Helpers shared by the figures of E1, Chapter 13, "Trees of relationship". One unit of a drawing is one inch on the
page. The animals are flat outlines that look to the right. Each one is made of a few closed curves of one colour, and
its lengths are shares of its body length, so they show the shape and not the true size."""

import math

from bhb.figlib import tint

CODE = "E1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def line(c, p, q, color="ink", width=1.3):
    """A straight line with round ends."""
    c.spline([p, q], color=color, width=width, cap="round")


def ring(x, y, rx, ry, n=16):
    return [(x + rx * math.cos(2 * math.pi * k / n), y + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


def leg(x0, x1, top, foot=0.0, thin=0.7):
    """An upright leg between x0 and x1 that gets a little thinner towards the foot."""
    m, h = (x0 + x1) / 2, (x1 - x0) / 2
    return [(m - h, top), (m - h * thin, foot + 0.03), (m - h * thin, foot), (m + h * thin * 1.25, foot), (m + h * thin, foot + 0.03),
            (m + h, top)]


# Each animal: "curves" are closed smooth outlines, "legs" are closed polygons, "lines" are strokes of the same colour
# with a width as a share of the length, "white" are thin white strokes, "eye" is the place and the radius of the eye.
ANIMALS = {
    "pig": dict(
        curves=[[(0.04, 0.34), (0.12, 0.45), (0.35, 0.49), (0.58, 0.47), (0.72, 0.46), (0.81, 0.42), (0.90, 0.33),
                 (0.985, 0.31), (1.0, 0.25), (0.975, 0.195), (0.86, 0.19), (0.74, 0.18), (0.60, 0.14), (0.35, 0.13),
                 (0.14, 0.17), (0.05, 0.25)]],
        legs=[leg(0.10, 0.20, 0.24), leg(0.24, 0.32, 0.18), leg(0.55, 0.63, 0.18), leg(0.65, 0.74, 0.22),
              [(0.70, 0.45), (0.80, 0.56), (0.845, 0.38)]],
        lines=[([(0.05, 0.36), (-0.02, 0.41), (-0.05, 0.36), (-0.01, 0.33), (0.0, 0.39), (-0.06, 0.43)], 0.016)],
        white=[[(0.70, 0.45), (0.755, 0.41), (0.845, 0.38)], [(0.93, 0.32), (0.945, 0.25), (0.93, 0.20)]], eye=(0.865, 0.33, 0.012)),
    "hippo": dict(
        curves=[[(0.01, 0.30), (0.05, 0.43), (0.20, 0.51), (0.42, 0.52), (0.60, 0.49), (0.70, 0.49), (0.77, 0.50),
                 (0.83, 0.46), (0.90, 0.40), (0.97, 0.40), (1.03, 0.33), (1.03, 0.22), (0.97, 0.15), (0.86, 0.14),
                 (0.77, 0.18), (0.68, 0.17), (0.58, 0.10), (0.38, 0.07), (0.18, 0.10), (0.05, 0.18)],
                ring(0.745, 0.515, 0.028, 0.035), ring(0.825, 0.475, 0.03, 0.022), ring(0.985, 0.395, 0.03, 0.02)],
        legs=[leg(0.07, 0.20, 0.20, thin=0.85), leg(0.24, 0.34, 0.14, thin=0.85), leg(0.50, 0.60, 0.14, thin=0.85), leg(0.62, 0.74, 0.20, thin=0.85)],
        lines=[([(0.02, 0.38), (-0.02, 0.32), (-0.02, 0.25)], 0.018)],
        white=[[(1.03, 0.24), (0.95, 0.215), (0.86, 0.235)]], eye=(0.805, 0.445, 0.013)),
    "cow": dict(
        curves=[[(0.05, 0.61), (0.12, 0.66), (0.40, 0.645), (0.62, 0.66), (0.72, 0.70), (0.80, 0.745), (0.88, 0.70),
                 (0.97, 0.575), (0.985, 0.52), (0.93, 0.495), (0.84, 0.56), (0.78, 0.50), (0.68, 0.36), (0.42, 0.31),
                 (0.16, 0.35), (0.06, 0.45)], ring(0.27, 0.32, 0.06, 0.05), ring(0.755, 0.715, 0.05, 0.02)],
        legs=[leg(0.06, 0.17, 0.46, thin=0.5), leg(0.19, 0.26, 0.38, thin=0.6), leg(0.55, 0.62, 0.38, thin=0.6), leg(0.62, 0.72, 0.44, thin=0.5)],
        lines=[([(0.05, 0.62), (0.0, 0.50), (0.0, 0.26)], 0.018), ([(0.81, 0.73), (0.80, 0.80), (0.85, 0.84)], 0.024)],
        white=[[(0.68, 0.40), (0.72, 0.52), (0.73, 0.66)]], eye=(0.865, 0.65, 0.012)),
    "camel": dict(
        curves=[[(0.07, 0.58), (0.16, 0.67), (0.26, 0.75), (0.35, 0.88), (0.42, 0.88), (0.50, 0.74), (0.60, 0.64),
                 (0.70, 0.59), (0.78, 0.66), (0.79, 0.82), (0.80, 0.95), (0.86, 1.0), (0.94, 0.965), (1.02, 0.91),
                 (1.01, 0.865), (0.92, 0.86), (0.875, 0.80), (0.88, 0.62), (0.82, 0.49), (0.70, 0.42), (0.45, 0.42),
                 (0.20, 0.44), (0.08, 0.49)], ring(0.815, 0.995, 0.018, 0.03)],
        legs=[leg(0.07, 0.17, 0.54, thin=0.45), leg(0.20, 0.27, 0.48, thin=0.5), leg(0.59, 0.66, 0.48, thin=0.5), leg(0.68, 0.77, 0.52, thin=0.45)],
        lines=[([(0.07, 0.58), (0.02, 0.48), (0.03, 0.36)], 0.018)], white=[], eye=(0.90, 0.945, 0.012)),
    "whale": dict(
        curves=[[(0.05, 0.145), (0.22, 0.19), (0.48, 0.235), (0.72, 0.245), (0.90, 0.215), (1.0, 0.17), (0.99, 0.13),
                 (0.88, 0.07), (0.68, 0.045), (0.46, 0.06), (0.24, 0.105), (0.05, 0.13)],
                [(0.08, 0.14), (0.02, 0.20), (-0.05, 0.225), (-0.02, 0.15), (-0.05, 0.075), (0.02, 0.09)],
                [(0.74, 0.08), (0.68, 0.01), (0.59, -0.03), (0.62, 0.03), (0.66, 0.08)]],
        legs=[[(0.22, 0.175), (0.215, 0.255), (0.26, 0.225), (0.32, 0.20)]], lines=[],
        white=[[(0.99, 0.15), (0.90, 0.135), (0.84, 0.15)], [(0.93, 0.115), (0.80, 0.085), (0.62, 0.075)],
               [(0.88, 0.09), (0.78, 0.065), (0.66, 0.058)]], eye=(0.835, 0.165, 0.008)),
    "trout": dict(
        curves=[[(0.12, 0.22), (0.30, 0.29), (0.55, 0.345), (0.80, 0.31), (0.97, 0.21), (0.95, 0.17), (0.80, 0.10), (0.55, 0.075), (0.30, 0.13)],
                [(0.16, 0.215), (0.06, 0.32), (-0.02, 0.36), (0.02, 0.21), (-0.02, 0.06), (0.06, 0.10)]],
        legs=[[(0.44, 0.32), (0.46, 0.43), (0.60, 0.335)], [(0.24, 0.26), (0.21, 0.32), (0.29, 0.28)],
              [(0.62, 0.09), (0.55, 0.01), (0.70, 0.09)], [(0.34, 0.13), (0.28, 0.04), (0.42, 0.10)]], lines=[],
        white=[[(0.80, 0.29), (0.765, 0.21), (0.80, 0.12)]], eye=(0.885, 0.235, 0.016)),
    "lungfish": dict(
        curves=[[(0.0, 0.17), (0.15, 0.24), (0.35, 0.28), (0.60, 0.28), (0.82, 0.255), (0.96, 0.20), (0.99, 0.165),
                 (0.93, 0.12), (0.75, 0.09), (0.55, 0.08), (0.35, 0.09), (0.15, 0.115)]], legs=[],
        lines=[([(0.74, 0.11), (0.66, 0.03), (0.54, 0.0)], 0.022), ([(0.36, 0.10), (0.28, 0.03), (0.18, 0.02)], 0.022)],
        white=[[(0.985, 0.15), (0.94, 0.15), (0.90, 0.165)]], eye=(0.90, 0.195, 0.013)),
    "frog": dict(
        curves=[[(0.06, 0.12), (0.18, 0.32), (0.42, 0.52), (0.60, 0.61), (0.69, 0.69), (0.78, 0.65), (0.92, 0.53),
                 (0.95, 0.46), (0.82, 0.38), (0.72, 0.20), (0.48, 0.08), (0.22, 0.05)],
                [(0.10, 0.10), (0.20, 0.28), (0.40, 0.30), (0.52, 0.20), (0.44, 0.06), (0.20, 0.02)]], legs=[],
        lines=[([(0.74, 0.34), (0.70, 0.16), (0.80, 0.03), (0.90, 0.02)], 0.055), ([(0.20, 0.04), (0.42, 0.02), (0.60, 0.02)], 0.05)],
        white=[[(0.94, 0.47), (0.82, 0.47), (0.72, 0.50)], [(0.16, 0.24), (0.36, 0.32), (0.52, 0.22), (0.44, 0.08)]], eye=(0.725, 0.625, 0.024)),
    "mouse": dict(
        curves=[[(0.24, 0.20), (0.28, 0.36), (0.42, 0.46), (0.60, 0.43), (0.72, 0.42), (0.84, 0.36), (0.99, 0.22), (0.95, 0.17),
                 (0.80, 0.13), (0.60, 0.08), (0.36, 0.07)], ring(0.71, 0.45, 0.065, 0.075)], legs=[],
        lines=[([(0.27, 0.14), (0.10, 0.06), (-0.04, 0.14), (-0.16, 0.10)], 0.02), ([(0.34, 0.09), (0.46, 0.02), (0.54, 0.02)], 0.045),
               ([(0.70, 0.13), (0.73, 0.03), (0.79, 0.02)], 0.035)],
        white=[], eye=(0.86, 0.275, 0.016)),
    "lizard": dict(
        curves=[[(-0.05, 0.045), (0.15, 0.085), (0.38, 0.15), (0.58, 0.18), (0.74, 0.175), (0.84, 0.215), (0.95, 0.19),
                 (1.0, 0.155), (0.94, 0.125), (0.82, 0.115), (0.62, 0.075), (0.40, 0.065), (0.15, 0.035)]], legs=[],
        lines=[([(0.44, 0.10), (0.34, 0.13), (0.36, 0.01), (0.42, 0.0)], 0.032), ([(0.72, 0.12), (0.64, 0.13), (0.68, 0.01), (0.74, 0.0)], 0.03)],
        white=[], eye=(0.895, 0.175, 0.012)),
    "crocodile": dict(
        curves=[[(-0.08, 0.05), (0.10, 0.13), (0.30, 0.19), (0.50, 0.21), (0.66, 0.185), (0.74, 0.21), (0.79, 0.195), (0.90, 0.15),
                 (1.02, 0.145), (1.03, 0.105), (0.90, 0.085), (0.72, 0.085), (0.60, 0.055), (0.38, 0.05), (0.12, 0.04)]],
        legs=[[(x, y), (x + 0.02, y + 0.045), (x + 0.045, y + 0.005)] for x, y in
              ((0.04, 0.09), (0.10, 0.12), (0.16, 0.145), (0.22, 0.165), (0.28, 0.18), (0.34, 0.19), (0.40, 0.198), (0.46, 0.20), (0.52, 0.20), (0.58, 0.19))],
        lines=[([(0.34, 0.10), (0.26, 0.07), (0.30, 0.0), (0.36, 0.0)], 0.045), ([(0.62, 0.10), (0.56, 0.06), (0.60, 0.0), (0.66, 0.0)], 0.04)],
        white=[[(1.02, 0.118), (0.92, 0.112), (0.78, 0.125)]], eye=(0.76, 0.18, 0.012)),
    "hen": dict(
        curves=[[(0.02, 0.86), (0.16, 0.74), (0.30, 0.62), (0.48, 0.58), (0.62, 0.70), (0.68, 0.88), (0.76, 0.93), (0.84, 0.87),
                 (0.83, 0.76), (0.84, 0.60), (0.78, 0.42), (0.60, 0.28), (0.38, 0.27), (0.18, 0.40), (0.04, 0.62), (-0.03, 0.78)],
                ring(0.70, 0.945, 0.03, 0.045), ring(0.755, 0.965, 0.03, 0.05), ring(0.81, 0.945, 0.025, 0.04), ring(0.845, 0.73, 0.022, 0.05)],
        legs=[[(0.83, 0.87), (0.95, 0.815), (0.83, 0.79)]],
        lines=[([(0.46, 0.30), (0.47, 0.02), (0.56, 0.01)], 0.028), ([(0.58, 0.30), (0.60, 0.02), (0.69, 0.01)], 0.028)],
        white=[[(0.24, 0.52), (0.36, 0.40), (0.56, 0.42), (0.64, 0.54)]], eye=(0.785, 0.86, 0.016)),
}


def animal(c, name, x, y, size, color=GREY, flip=False):
    """The animal `name` with its feet at y, centred on x, with a body length of `size` inches."""
    a = ANIMALS[name]
    s = -size if flip else size
    q = lambda pts: [(x + (u - 0.5) * s, y + v * size) for u, v in pts]  # noqa: E731
    for pts, wide in a["lines"]:
        c.spline(q(pts), color=color, width=max(0.7, wide * size * 72), cap="round")
    for pts in a["legs"]:
        c.polygon(q(pts), fill=color, color=color, width=0.2)
    for pts in a["curves"]:
        c.spline(q(pts), closed=True, fill=color, color=color, width=0.2)
    for pts in a["white"]:
        c.spline(q(pts), color="white", width=max(0.5, 0.9 * size))
    u, v, r = a["eye"]
    c.circle(q([(u, v)])[0], max(0.011, r * size), fill="white", color=None)


def caterpillar(c, xs, top, slope, stem=0.18, color="ink", width=1.4):
    """A tree with slanted lines in which the tips leave one by one from the left. `xs` are the places of the tips at
    the height `top`. Returns the nodes from the oldest to the youngest."""
    last = xs[-1]
    nodes = [((x + last) / 2, top - slope * (last - x) / 2) for x in xs[:-1]]
    for x, n in zip(xs[:-1], nodes, strict=True):
        line(c, (x, top), n, color=color, width=width)
    line(c, (last, top), nodes[0], color=color, width=width)
    if stem:
        line(c, nodes[0], (nodes[0][0], nodes[0][1] - stem), color=color, width=width)
    return nodes


def ringed(c, p, r=0.065, color="accent"):
    c.circle(p, r, fill="white", color=color, width=1.8)


def squared(c, p, r=0.058, color="accent"):
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=color, width=1.8)


def scissors(c, x, y, size, angle=0.0, color="ink"):
    """A pair of scissors whose blades open towards `angle` (degrees); the tips of the blades stand around (x, y)."""
    a = math.radians(angle)

    def q(u, v):
        return x + size * (u * math.cos(a) - v * math.sin(a)), y + size * (u * math.sin(a) + v * math.cos(a))
    for s in (1, -1):
        c.polygon([q(0.12, 0.20 * s), q(-0.44, 0.045 * s), q(-0.50, -0.055 * s), q(-0.40, -0.03 * s)], fill=color, color=color,
                  width=0.3)
        line(c, q(-0.46, 0), q(-0.70, -0.11 * s), color=color, width=1.6)
        c.circle(q(-0.83, -0.17 * s), 0.13 * size, fill=None, color=color, width=1.5)


def time_arrow(c, p, q, words, pos, at=None):
    c.arrow(p, q, color="muted", width=1.1)
    m = at or ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    say(c, *m, words, pos=pos, color="mutedtext")
