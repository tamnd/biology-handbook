"""Helpers shared by the figures of A2, Chapter 4, "Bones and joints". One unit of a drawing is one inch on the page unless the program says otherwise."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A2"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.92)
SHADE = tint("accent", 0.72)
LIGHT = tint("accent", 0.86)
BONE = tint("membrane", 0.80)
BONE_DARK = tint("membrane", 0.62)
CARTILAGE = tint("water", 0.76)
MARROW = tint("rna", 0.72)
BLOOD = tint("energy", 0.30)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    p = sh.blob(a, b or a, rough=0, n=n)
    return sh.place(p, (x, y), angle, 1.0)


def cell(c, x, y, a, b=0.0, fill="white", nucleus=0.35, angle=0.0, color="ink", width=0.7, dot=GREY):
    """A cell as an oval with its nucleus."""
    b = b or a
    c.polygon(oval(x, y, a, b, angle=angle), fill=fill, color=color, width=width)
    if nucleus:
        c.polygon(oval(x, y, a * nucleus, b * nucleus * 1.1, 24, angle=angle), fill=dot, color=None)


def osteocyte(c, x, y, s, angle=0.0, arms=5, color="ink"):
    """A small dark cell in bone with thin arms, about 2 s long."""
    u, v = np.array([math.cos(angle), math.sin(angle)]), np.array([-math.sin(angle), math.cos(angle)])
    o = np.array([x, y])
    for m in (1, -1):
        for k in np.linspace(-0.8, 0.8, arms):
            a = o + u * s * k + m * v * s * 0.2
            c.spline([a, a + m * v * s * 0.45 + u * s * k * 0.25, a + m * v * s * 0.95 + u * s * k * 0.35], color=color, width=0.35)
    c.polygon(oval(x, y, s, s * 0.38, 24, angle=math.degrees(angle)), fill=color, color=None)


def long_bone(cx, y0, y1, shaft, end, n=60):
    """The outline of a simple long bone that stands upright, `shaft` and `end` are the half widths. Returns the right side from the bottom to the top."""
    h = y1 - y0
    q = [(0.0, y0), (0.55 * end, y0 + 0.004 * h), (end, y0 + 0.07 * h), (0.88 * end, y0 + 0.14 * h), (shaft * 1.12, y0 + 0.26 * h), (shaft, y0 + 0.5 * h),
         (shaft * 1.12, y1 - 0.26 * h), (0.88 * end, y1 - 0.14 * h), (end, y1 - 0.07 * h), (0.55 * end, y1 - 0.004 * h), (0.0, y1)]
    p = sh.spline(q, 8)
    return np.vstack([p + [cx, 0], (p * [-1, 1])[::-1][1:-1] + [cx, 0]])


# ------------------------------------------------------------------------------------------------ solid bodies
class View:
    """A simple camera for solid models: parallel rays, the light from above on the left. Faces are painted from the back to the front."""

    def __init__(self, turn=-62.0, high=24.0, at=(0.0, 0.0), s=1.0):
        a, b = math.radians(turn), math.radians(high)
        self.r = np.array([-math.sin(a), math.cos(a), 0.0])
        self.f = np.array([math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)])
        self.u = np.cross(self.f, self.r)
        self.at, self.s, self.faces = np.asarray(at, float), s, []
        k = -0.55 * self.r + 0.75 * self.u + 0.55 * self.f
        self.sun = k / np.linalg.norm(k)

    def p(self, q):
        q = np.asarray(q, float)
        return np.stack([q @ self.r, q @ self.u], axis=-1) * self.s + self.at

    def add(self, grid, colour, dark=0.45, pale=0.90, out=None):
        """A net of points [m, n, 3] as faces. out=(point, 1) leaves out the faces that look away from the reader when the outside is the side away from the point, and out=(point, -1) when it is the side of the point."""
        g = np.asarray(grid, float)
        for i in range(g.shape[0] - 1):
            for j in range(g.shape[1] - 1):
                q = np.array([g[i, j], g[i + 1, j], g[i + 1, j + 1], g[i, j + 1]])
                n = np.cross(q[2] - q[0], q[3] - q[1])
                m = np.linalg.norm(n)
                if m < 1e-9:
                    continue
                n = n / m
                if out is not None:
                    n = n if out[1] * float(n @ (q.mean(0) - np.asarray(out[0], float))) > 0 else -n
                    if n @ self.f < -0.02:
                        continue
                if n @ self.f < 0:
                    n = -n
                t = 0.5 + 0.5 * float(n @ self.sun)
                k = round(dark + (pale - dark) * t, 2)
                k = round(k / 0.04) * 0.04
                self.faces.append((float(q.mean(0) @ self.f), q, tint(colour, round(k, 2))))

    def show(self, c):
        for _, q, fill in sorted(self.faces, key=lambda a: a[0]):
            c.polygon(self.p(q), fill=fill, color=fill, width=0.35)
        self.faces = []

    def arrow(self, c, pts, both=True, width=1.3, color="ink"):
        c.path(self.p(pts), color=color, width=width, arrow="<->" if both else "->")


def net(f, us, vs):
    return np.array([[f(u, v) for v in vs] for u in us])


def rod(r, z0, z1, n=20, k=5, axis="z", lid=True, at=(0, 0, 0)):
    """The nets of a cylinder with its lids along the axis."""
    def turn(p):
        x, y, z = p
        q = {"z": (x, y, z), "y": (x, z, y), "x": (z, x, y)}[axis]
        return np.array(q, float) + at
    t = np.linspace(0, 2 * math.pi, n + 1)
    out = [net(lambda a, z: turn((r * math.cos(a), r * math.sin(a), z)), t, np.linspace(z0, z1, k))]
    if lid:
        for z in (z0, z1):
            out.append(net(lambda a, q: turn((q * math.cos(a), q * math.sin(a), z)), t, np.linspace(0, r, 4)))
    return out


def brick(x0, x1, y0, y1, z0, z1, n=6):
    """The nets of a block."""
    X, Y, Z = (np.linspace(a, b, n) for a, b in ((x0, x1), (y0, y1), (z0, z1)))
    out = [net(lambda a, b: (a, b, z), X, Y) for z in (z0, z1)]
    out += [net(lambda a, b: (a, y, b), X, Z) for y in (y0, y1)]
    out += [net(lambda a, b: (x, a, b), Y, Z) for x in (x0, x1)]
    return out
