"""Helpers shared by the figures of A1, Chapter 3, "Trees, not ladders". One unit of a drawing is one inch on the page.
The animals are flat outlines that look to the right. Their lengths are shares of the body length (of the height for the
human and the sitting cat), so they show the shape and not the true size."""

import math

from bhb.figlib import tint

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)
STEP = 0.165                    # the distance of two lines of one label


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - STEP * k), r"\strut " + one, pos=pos, color=color, **kw)


def bold(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def line(c, *pts, color="ink", width=1.3):
    """Straight lines with round ends from point to point."""
    for p, q in zip(pts[:-1], pts[1:], strict=True):
        c.spline([p, q], color=color, width=width, cap="round")


def oval(x, y, rx, ry=None, n=20, turn=0.0):
    ry, a = rx if ry is None else ry, math.radians(turn)
    out = []
    for k in range(n):
        u, v = rx * math.cos(2 * math.pi * k / n), ry * math.sin(2 * math.pi * k / n)
        out.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    return out


def ringed(c, p, r=0.062, color="accent"):
    c.circle(p, r, fill="white", color=color, width=1.8)


def squared(c, p, r=0.056, color="accent"):
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=color, width=1.8)


def leg(x0, x1, top, foot=0.0, thin=0.7):
    """An upright leg between x0 and x1 that gets a little thinner towards the foot."""
    m, h = (x0 + x1) / 2, (x1 - x0) / 2
    return [(m - h, top), (m - h * thin, foot + 0.03), (m - h * thin, foot), (m + h * thin * 1.25, foot), (m + h * thin, foot + 0.03),
            (m + h, top)]


# Each animal: "curves" are closed smooth outlines, "legs" are closed polygons, "lines" are strokes of the same colour
# with a width as a share of the length, "white" are thin white strokes, "eye" is the place and the radius of the eye.
ANIMALS = {
    "cat": dict(
        curves=[[(0.03, 0.44), (0.12, 0.53), (0.35, 0.53), (0.58, 0.54), (0.74, 0.60), (0.86, 0.62), (0.90, 0.52), (0.82, 0.42), (0.74, 0.30),
                 (0.58, 0.29), (0.42, 0.31), (0.24, 0.29), (0.08, 0.30)],
                oval(0.885, 0.625, 0.10, 0.092), oval(0.965, 0.59, 0.042, 0.036)],
        legs=[leg(0.05, 0.18, 0.38, thin=0.52), leg(0.20, 0.30, 0.34, thin=0.55), leg(0.55, 0.65, 0.34, thin=0.55),
              leg(0.66, 0.78, 0.38, thin=0.52), [(0.792, 0.65), (0.80, 0.80), (0.88, 0.71)], [(0.885, 0.71), (0.945, 0.80), (0.968, 0.66)]],
        lines=[([(0.06, 0.45), (-0.07, 0.44), (-0.16, 0.55), (-0.17, 0.72), (-0.10, 0.82)], 0.05)], white=[], eye=(0.925, 0.645, 0.014)),
    "sitting": dict(
        curves=[[(0.14, 0.02), (0.06, 0.18), (0.11, 0.38), (0.22, 0.56), (0.34, 0.70), (0.48, 0.76), (0.60, 0.70), (0.63, 0.54), (0.615, 0.36),
                 (0.60, 0.20), (0.60, 0.04), (0.40, -0.005)],
                oval(0.50, 0.80, 0.165, 0.135), oval(0.625, 0.755, 0.062, 0.050), oval(0.64, 0.022, 0.055, 0.03)],
        legs=[[(0.345, 0.83), (0.345, 1.02), (0.47, 0.925)], [(0.51, 0.93), (0.60, 1.02), (0.635, 0.86)]],
        lines=[([(0.16, 0.05), (0.0, 0.02), (-0.18, 0.05), (-0.30, 0.15)], 0.065)],
        white=[[(0.44, 0.05), (0.33, 0.07), (0.26, 0.17), (0.32, 0.30), (0.44, 0.33)], [(0.51, 0.01), (0.52, 0.20), (0.51, 0.36)]],
        eye=(0.575, 0.825, 0.017)),
    "human": dict(
        curves=[oval(0.51, 0.925, 0.062, 0.072)], legs=[],
        lines=[([(0.50, 0.86), (0.50, 0.78)], 0.06), ([(0.495, 0.755), (0.495, 0.57)], 0.155),
               ([(0.50, 0.53), (0.565, 0.29), (0.545, 0.04), (0.62, 0.025)], 0.072),
               ([(0.48, 0.53), (0.46, 0.30), (0.355, 0.07), (0.42, 0.025)], 0.072),
               ([(0.51, 0.78), (0.60, 0.64), (0.71, 0.56)], 0.048), ([(0.47, 0.78), (0.39, 0.64), (0.37, 0.49)], 0.048)],
        white=[], eye=None),
    "tuna": dict(
        curves=[[(0.10, 0.215), (0.30, 0.30), (0.55, 0.355), (0.80, 0.315), (0.95, 0.235), (0.985, 0.205), (0.92, 0.155), (0.76, 0.09),
                 (0.55, 0.065), (0.30, 0.125), (0.10, 0.19)]],
        legs=[[(0.13, 0.205), (0.06, 0.27), (-0.03, 0.43), (-0.005, 0.30), (0.02, 0.205), (-0.005, 0.11), (-0.03, -0.02), (0.06, 0.14)],
              [(0.70, 0.335), (0.63, 0.46), (0.60, 0.38), (0.52, 0.35)], [(0.46, 0.33), (0.375, 0.435), (0.385, 0.31)],
              [(0.46, 0.09), (0.365, -0.015), (0.385, 0.11)], [(0.33, 0.30), (0.29, 0.33), (0.29, 0.29)], [(0.25, 0.27), (0.21, 0.30), (0.21, 0.255)],
              [(0.33, 0.12), (0.29, 0.085), (0.29, 0.135)], [(0.25, 0.145), (0.21, 0.115), (0.21, 0.165)]], lines=[],
        white=[[(0.80, 0.30), (0.77, 0.20), (0.80, 0.11)], [(0.74, 0.135), (0.55, 0.125), (0.32, 0.165)], [(0.73, 0.175), (0.55, 0.17), (0.34, 0.19)]],
        eye=(0.895, 0.23, 0.015)),
    "frog": dict(
        curves=[[(0.06, 0.12), (0.18, 0.32), (0.42, 0.52), (0.60, 0.61), (0.69, 0.69), (0.78, 0.65), (0.92, 0.53),
                 (0.95, 0.46), (0.82, 0.38), (0.72, 0.20), (0.48, 0.08), (0.22, 0.05)],
                [(0.10, 0.10), (0.20, 0.28), (0.40, 0.30), (0.52, 0.20), (0.44, 0.06), (0.20, 0.02)]], legs=[],
        lines=[([(0.74, 0.34), (0.70, 0.16), (0.80, 0.03), (0.90, 0.02)], 0.055), ([(0.20, 0.04), (0.42, 0.02), (0.60, 0.02)], 0.05)],
        white=[[(0.94, 0.47), (0.82, 0.47), (0.72, 0.50)], [(0.16, 0.24), (0.36, 0.32), (0.52, 0.22), (0.44, 0.08)]], eye=(0.725, 0.625, 0.024)),
    "hen": dict(
        curves=[[(0.02, 0.86), (0.16, 0.74), (0.30, 0.62), (0.48, 0.58), (0.62, 0.70), (0.68, 0.88), (0.76, 0.93), (0.84, 0.87),
                 (0.83, 0.76), (0.84, 0.60), (0.78, 0.42), (0.60, 0.28), (0.38, 0.27), (0.18, 0.40), (0.04, 0.62), (-0.03, 0.78)],
                oval(0.70, 0.945, 0.03, 0.045), oval(0.755, 0.965, 0.03, 0.05), oval(0.81, 0.945, 0.025, 0.04), oval(0.845, 0.73, 0.022, 0.05)],
        legs=[[(0.83, 0.87), (0.95, 0.815), (0.83, 0.79)]],
        lines=[([(0.46, 0.30), (0.47, 0.02), (0.56, 0.01)], 0.028), ([(0.58, 0.30), (0.60, 0.02), (0.69, 0.01)], 0.028)],
        white=[[(0.24, 0.52), (0.36, 0.40), (0.56, 0.42), (0.64, 0.54)]], eye=(0.785, 0.86, 0.016)),
    "platypus": dict(
        curves=[[(0.20, 0.20), (0.36, 0.30), (0.56, 0.30), (0.72, 0.26), (0.83, 0.235), (0.86, 0.17), (0.78, 0.11), (0.55, 0.06), (0.34, 0.07),
                 (0.20, 0.13)],
                [(0.27, 0.23), (0.12, 0.245), (-0.02, 0.22), (-0.06, 0.15), (0.06, 0.11), (0.26, 0.12)],
                [(0.84, 0.215), (0.92, 0.185), (1.02, 0.175), (1.06, 0.145), (1.0, 0.12), (0.92, 0.115), (0.84, 0.13)]],
        legs=[], lines=[([(0.34, 0.12), (0.28, 0.04), (0.36, 0.015), (0.40, 0.015)], 0.055), ([(0.70, 0.12), (0.68, 0.04), (0.76, 0.015), (0.80, 0.015)], 0.055)],
        white=[[(0.865, 0.225), (0.85, 0.17), (0.865, 0.115)], [(0.24, 0.23), (0.225, 0.17), (0.24, 0.12)]], eye=(0.80, 0.205, 0.013)),
    "fly": dict(
        curves=[oval(0.27, 0.36, 0.24, 0.135, turn=8), oval(0.60, 0.42, 0.17, 0.155), oval(0.85, 0.40, 0.11, 0.125)],
        legs=[], lines=[([(0.50, 0.32), (0.34, 0.20), (0.22, 0.0)], 0.03), ([(0.56, 0.30), (0.46, 0.16), (0.40, 0.0)], 0.03),
                        ([(0.60, 0.30), (0.62, 0.15), (0.56, 0.0)], 0.03), ([(0.64, 0.30), (0.72, 0.15), (0.70, 0.0)], 0.03),
                        ([(0.68, 0.32), (0.84, 0.18), (0.84, 0.0)], 0.03), ([(0.70, 0.34), (0.94, 0.22), (1.0, 0.0)], 0.03),
                        ([(0.90, 0.30), (0.95, 0.22)], 0.04)],
        white=[], eye=None),
    "jellyfish": dict(
        curves=[[(0.14, 0.62), (0.18, 0.82), (0.34, 0.96), (0.50, 1.0), (0.66, 0.96), (0.82, 0.82), (0.86, 0.62), (0.74, 0.66), (0.62, 0.60),
                 (0.50, 0.66), (0.38, 0.60), (0.26, 0.66)]], legs=[],
        lines=[([(0.18, 0.62), (0.13, 0.44), (0.20, 0.26), (0.14, 0.06)], 0.022), ([(0.29, 0.62), (0.25, 0.44), (0.31, 0.26), (0.26, 0.10)], 0.022),
               ([(0.71, 0.62), (0.75, 0.44), (0.69, 0.26), (0.74, 0.10)], 0.022), ([(0.82, 0.62), (0.87, 0.44), (0.80, 0.26), (0.86, 0.06)], 0.022),
               ([(0.44, 0.62), (0.40, 0.44), (0.46, 0.28), (0.42, 0.16)], 0.055), ([(0.56, 0.62), (0.60, 0.44), (0.54, 0.28), (0.58, 0.16)], 0.055)],
        white=[[(0.28, 0.82), (0.38, 0.90), (0.50, 0.92)]], eye=None),
    "fish": dict(
        curves=[[(0.14, 0.24), (0.28, 0.35), (0.50, 0.44), (0.72, 0.40), (0.92, 0.26), (0.97, 0.21), (0.90, 0.15), (0.70, 0.07), (0.48, 0.05), (0.28, 0.12),
                 (0.14, 0.18)]],
        legs=[[(0.17, 0.21), (-0.01, 0.38), (0.05, 0.21), (-0.01, 0.04)], [(0.44, 0.41), (0.36, 0.55), (0.30, 0.34)], [(0.48, 0.07), (0.34, -0.05), (0.28, 0.14)]],
        lines=[], white=[[(0.78, 0.37), (0.745, 0.23), (0.78, 0.10)]], eye=(0.86, 0.25, 0.05)),
}
ANIMALS["blind"] = dict(ANIMALS["fish"], eye=None)


def worm(c, x, y, size, color=GREY, flip=False, rings=15):
    """A compost worm with its rings and its saddle; y is the ground."""
    s = -size if flip else size
    n = 48
    us = [k / n for k in range(n + 1)]
    mid = [(u - 0.5, 0.085 + 0.05 * math.sin(2.1 * math.pi * u + 0.6)) for u in us]

    def wide(u):
        end = min(1.0, (u / 0.10) ** 0.6 if u < 0.10 else 1.0, ((1 - u) / 0.16) ** 0.7 if u > 0.84 else 1.0)
        return 0.052 * end + (0.009 if 0.64 < u < 0.78 else 0.0)

    def side(k, sign, grow=1.0):
        a, b = mid[max(0, k - 1)], mid[min(n, k + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        t = wide(us[k]) * sign * grow
        return x + s * (mid[k][0] - (b[1] - a[1]) / d * t), y + size * (mid[k][1] + (b[0] - a[0]) / d * t)
    c.polygon([side(k, 1) for k in range(n + 1)] + [side(k, -1) for k in range(n, -1, -1)], fill=color, color=color, width=0.3)
    for r in range(1, rings + 1):
        u = r / (rings + 1)
        if 0.64 < u < 0.78:
            continue
        k = round(u * n)
        c.spline([side(k, 0.95), side(k, -0.95)], color="white", width=max(0.5, 0.9 * size))


def star(x, y, r, arm=5, waist=0.42, turn=90.0):
    """The outline of a starfish with round arms."""
    out = []
    for k in range(arm):
        for da, q in ((-36, waist), (-9, 0.92), (0, 1.0), (9, 0.92)):
            a = math.radians(turn + 360 * k / arm + da)
            out.append((x + r * q * math.cos(a), y + r * q * math.sin(a)))
    return out


def starfish(c, x, y, size, color=GREY):
    c.spline(star(x, y + size / 2, size / 2), closed=True, fill=color, color=color, width=0.2)


def animal(c, name, x, y, size, color=GREY, flip=False):
    """The animal `name` with its feet at y, centred on x, with a body length of `size` inches."""
    if name == "worm":
        return worm(c, x, y, size, color, flip)
    if name == "starfish":
        return starfish(c, x, y, size, color)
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
    if name == "fly":
        c.spline(q([(0.60, 0.53), (0.36, 0.66), (0.08, 0.62), (-0.06, 0.50), (0.10, 0.46), (0.40, 0.48)]), closed=True, fill="white", color=color,
                 width=max(0.6, 1.2 * size))
        c.spline(q(oval(0.88, 0.43, 0.055, 0.075)), closed=True, fill="white", color=None, width=0)
    if a["eye"]:
        u, v, r = a["eye"]
        c.circle(q([(u, v)])[0], max(0.011, r * size), fill="white", color=None)


def join(c, tips, nodes, order, stem=None, width=1.4, color="ink", side=False):
    """A tree with straight slanting lines. `tips` gives the point of each name, `nodes` the point of each node, `order`
    the pairs (node, its two branches). With `side` the lines have square corners and time runs to the right."""
    pts = {**tips, **nodes}
    for n, kids in order:
        for k in kids:
            if side:
                c.path([pts[n], (pts[n][0], pts[k][1]), pts[k]], color=color, width=width)
            else:
                line(c, pts[n], pts[k], color=color, width=width)
    if stem:
        line(c, pts[order[-1][0]], stem, color=color, width=width)


def time_arrow(c, p, q, words, pos, at=None):
    c.arrow(p, q, color="muted", width=1.1)
    m = at or ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    say(c, *m, words, pos=pos, color="mutedtext")


def crab(c, x, y, s, color=GREY, edge="white"):
    """A horseshoe crab from above with the head to the top; s is its length with the spike, y its middle."""
    q = lambda pts: [(x + u * s, y + v * s) for u, v in pts]  # noqa: E731
    mirror = lambda pts: pts + [(-u, v) for u, v in reversed(pts)]  # noqa: E731
    c.polygon(q([(-0.02, -0.12), (0.0, -0.52), (0.02, -0.12)]), fill=color, color=color, width=0.4)
    c.polygon(q(mirror([(0.16, 0.06), (0.20, 0.0), (0.225, -0.05), (0.18, -0.055), (0.195, -0.105), (0.145, -0.10), (0.155, -0.15), (0.05, -0.17)])),
              fill=color, color=color, width=0.4)
    front = [(0.0, 0.47), (0.12, 0.45), (0.23, 0.37), (0.285, 0.23), (0.285, 0.07), (0.265, -0.04), (0.215, 0.02), (0.14, 0.075), (0.0, 0.085)]
    c.spline(q(front + [(-u, v) for u, v in reversed(front[1:-1])]), closed=True, fill=color, color=edge, width=0.8)
    for k in (1, -1):
        c.spline(q([(0.07 * k, 0.12), (0.10 * k, 0.24), (0.07 * k, 0.36)]), color=edge, width=0.8)
        c.circle(q([(0.165 * k, 0.24)])[0], 0.02 * s, fill=edge, color=None)
    c.spline(q([(0.0, 0.10), (0.0, 0.30)]), color=edge, width=0.8)


class Part:
    """A part of the canvas c whose origin lies at (dx, dy), so that one drawing can stand at several places."""

    def __init__(self, c, dx, dy=0.0):
        self.c, self.dx, self.dy = c, dx, dy

    def at(self, p):
        return p[0] + self.dx, p[1] + self.dy

    def text(self, p, *a, **k):
        self.c.text(self.at(p), *a, **k)

    def circle(self, p, *a, **k):
        self.c.circle(self.at(p), *a, **k)

    def segment(self, p, q, **k):
        self.c.segment(self.at(p), self.at(q), **k)

    def arrow(self, p, q, **k):
        self.c.arrow(self.at(p), self.at(q), **k)

    def spline(self, pts, **k):
        self.c.spline([self.at(p) for p in pts], **k)

    def path(self, pts, **k):
        self.c.path([self.at(p) for p in pts], **k)

    def polygon(self, pts, **k):
        self.c.polygon([self.at(p) for p in pts], **k)
