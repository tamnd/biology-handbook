"""Shared helpers for the figures of E4, Chapter 7, The Cambrian seas. The drawings are our own and simplified, made from
the measurements and descriptions of the pages of the Royal Ontario Museum on the Burgess Shale and of the papers named
in each program. No picture was traced.

One unit of a drawing is one inch on the page. An animal has the length 1 and looks to the right. An animal is a list of
parts (kind, points, role); paint() draws it alive (LIVE) or as a flat film in stone (FILM)."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label
SEA = tint("water", 0.84)
MUD = tint("muted", 0.70)
DARK = tint("muted", 0.52)
SAND = tint("membrane", 0.78)
SLAB = tint("ink", 0.38)
YELLOW = tint("membrane", 0.62)
SKIN = tint("membrane", 0.62)

LIVE = dict(body=tint("membrane", 0.60), part=tint("membrane", 0.74), far=tint("membrane", 0.88), hard=tint("membrane", 0.28), eye="ink", line="ink", edge="ink", soft="ink")
FILM = dict(body=tint("ink", 0.90), part=tint("ink", 0.82), far=tint("ink", 0.72), hard=tint("ink", 0.97), eye="ink", line="ink", edge="ink", soft=tint("ink", 0.92))
PLAIN = dict(body="white", part="white", far="white", hard="white", eye="ink", line="ink", edge="ink", soft="ink")


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), "\\strut \\textbf{" + words + "}", pos=pos)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def leaf(root, turn, long, wide, n=9, tip=0.0):
    """A blade from its root in the direction turn (degrees); tip > 0 bends it."""
    u = np.linspace(0, 1, n)
    half = wide / 2 * np.sin(math.pi * np.clip(0.12 + 0.88 * u, 0, 1)) ** 0.7
    mid = np.stack([u * long, tip * long * u**2], axis=1)
    up, down = mid + np.stack([0 * u, half], axis=1), mid - np.stack([0 * u, half], axis=1)
    return sh.place(np.vstack([down, up[::-1]]), root, turn, 1.0, False)


def paint(c, parts, x, y, s, turn=0.0, flip=False, look=LIVE, width=0.7):
    for kind, pts, role in parts:
        p = sh.place(np.asarray(pts, float), (x, y), turn, s, flip)
        if kind == "poly":
            c.polygon(p, fill=look[role], color=look["edge"], width=width)
        elif kind == "dot":
            c.polygon(p, fill=look[role], color=None)
        elif kind == "thin":
            c.path(p, color=look[role], width=width * 0.6)
        else:
            c.path(p, color=look[role], width=width * float(kind))


def at(line, u):
    """The point at the share u of the length of a curve."""
    p = np.asarray(line, float)
    s = sh.steps(p)
    v = u * s[-1]
    return np.array([np.interp(v, s, p[:, 0]), np.interp(v, s, p[:, 1])])


# ------------------------------------------------------------------------------------------------ the animals
def claw(root, s=1.0, turn=0.0, mirror=False, role="part", spines=True, bend=1.0):
    """The jointed claw of Anomalocaris: 14 pieces with spines on the inner side."""
    k = np.linspace(0, 1, 29)
    a = -bend * np.radians(150) * k**1.25
    d = np.stack([np.cos(a), np.sin(a)], axis=1) / 28
    mid = np.vstack([[0, 0], np.cumsum(d[:-1], axis=0)])
    wide = np.interp(k, [0, 0.25, 0.8, 1], [0.15, 0.17, 0.09, 0.03])
    n = sh.normals(mid)
    out = []
    if spines:
        for i in range(3, 27, 4):
            r = mid[i] + n[i] * wide[i] * 0.42
            out.append(("1.4", np.array([r, r + n[i] * 0.13 + 0.03 * sh.tangents(mid)[i]]), "soft"))
    out.append(("poly", sh.tube(mid, wide), role))
    for i in range(2, 28, 2):
        out.append(("thin", np.array([mid[i] - n[i] * wide[i] * 0.5, mid[i] + n[i] * wide[i] * 0.5]), "line"))
    return [(kd, sh.place(np.asarray(p) * ([1, -1] if mirror else [1, 1]), root, turn, s, False), r) for kd, p, r in out]


def anomalocaris(claws=True):
    """From the side. The most complete body is 25 cm long."""
    u = np.linspace(0, 1, 30)
    half = np.interp(u, [0, 0.1, 0.35, 0.65, 0.85, 0.95, 1], [0.014, 0.028, 0.055, 0.075, 0.072, 0.055, 0.03])
    mid = np.stack([u, 0.03 * np.sin(math.pi * u)], axis=1)
    out = []
    for a, long in ((150, 0.20), (128, 0.22), (106, 0.19)):
        out.append(("poly", leaf((0.035, 0.01), a, long, 0.07), "part"))
    if claws:
        out += claw((0.965, 0.03), 0.30, 12, role="far")
    for k in range(13):
        x = 0.10 + 0.70 * k / 12
        long = np.interp(x, [0.1, 0.35, 0.65, 0.8], [0.07, 0.14, 0.19, 0.16])
        out.append(("poly", leaf((x + 0.05, 0.03 * math.sin(math.pi * x) + 0.02), -142, long + 0.05, 0.10), "far"))
    out.append(("poly", sh.tube(mid, 2 * half), "body"))
    for k in range(13):
        x = 0.10 + 0.70 * k / 12
        long = np.interp(x, [0.1, 0.35, 0.65, 0.8], [0.07, 0.14, 0.19, 0.16])
        out.append(("poly", leaf((x + 0.03, 0.03 * math.sin(math.pi * x) - 0.005), -128, long, 0.085), "part"))
    out.append(("1.8", [(0.90, 0.05), (0.915, 0.105)], "soft"))
    out.append(("poly", oval(0.918, 0.12, 0.036, 0.028), "hard"))
    if claws:
        out += claw((0.955, -0.005), 0.32, -4, role="part")
    return out


def anomalocaris_below():
    """From below, head to the right, half width about 0.33."""
    out = []
    for s in (1, -1):
        for a, long in ((172, 0.17), (150, 0.19), (128, 0.17)):
            out.append(("poly", leaf((0.05, 0.01 * s), a * s, long, 0.06), "part"))
        for k in range(13):
            x = 0.09 + 0.70 * k / 12
            long = np.interp(x, [0.09, 0.35, 0.6, 0.8], [0.09, 0.21, 0.25, 0.20])
            out.append(("poly", leaf((x, 0.03 * s), 118 * s, long, 0.085), "part"))
        out.append(("2.2", [(0.90, 0.06 * s), (0.915, 0.15 * s)], "soft"))
        out.append(("poly", oval(0.92, 0.175 * s, 0.034, 0.042), "hard"))
        out += claw((0.975, 0.055 * s), 0.34, 52 * s, mirror=s < 0, role="part")
    u = np.linspace(0, 1, 30)
    half = np.interp(u, [0, 0.1, 0.4, 0.7, 0.82, 0.92, 1], [0.012, 0.03, 0.06, 0.075, 0.085, 0.10, 0.055])
    out.append(("poly", sh.tube(np.stack([u, 0 * u], axis=1), 2 * half), "body"))
    for k in range(11):
        x = 0.12 + 0.62 * k / 10
        h = np.interp(x, u, half)
        out.append(("thin", curve([(x - 0.015, -h * 0.9), (x + 0.01, 0), (x - 0.015, h * 0.9)], 6), "line"))
    return out + ring((0.90, 0.0), 0.07, 3)


def ring(o, r, large=4, n=32):
    """A mouth: plates round a hole; `large` of them are larger. n small plates, or fewer for the mouth with three."""
    o = np.array(o, float)
    out = [("poly", oval(o[0], o[1], r, r, 48), "hard")]
    for k in range(n):
        a = 2 * math.pi * k / n
        v = np.array([math.cos(a), math.sin(a)])
        out.append(("thin", [o + v * r * 0.42, o + v * r], "soft"))
    for k in range(large):
        a = 2 * math.pi * k / large + (0 if large == 4 else math.pi)
        v, p = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        out.append(("poly", [o + v * r * 0.36 - p * r * 0.13, o + v * r * 1.02 - p * r * 0.24, o + v * r * 1.02 + p * r * 0.24, o + v * r * 0.36 + p * r * 0.13], "hard"))
    out.append(("poly", oval(o[0], o[1], 0.36 * r, 0.36 * r, 24), "far"))
    return out


def opabinia():
    """From the side: 15 pieces with lobes, a tail fan, five eyes, a nozzle with a claw."""
    u = np.linspace(0, 1, 30)
    half = np.interp(u, [0, 0.12, 0.4, 0.8, 0.93, 1], [0.016, 0.035, 0.052, 0.062, 0.062, 0.035])
    mid = np.stack([u, 0.02 * np.sin(math.pi * u)], axis=1)
    out = []
    for a, long in ((148, 0.17), (125, 0.19), (102, 0.16)):
        out.append(("poly", leaf((0.05, 0.015), a, long, 0.065), "part"))
    out.append(("poly", sh.tube(mid, 2 * half), "body"))
    for k in range(15):
        x = 0.09 + 0.76 * k / 14
        long = np.interp(x, [0.09, 0.4, 0.85], [0.08, 0.13, 0.13])
        out.append(("poly", leaf((x + 0.02, 0.005), -112, long, 0.062), "part"))
    for x, y in ((0.89, 0.105), (0.925, 0.125), (0.955, 0.105), (0.985, 0.085), (0.915, 0.085)):
        out.append(("1.4", [(x - 0.004, 0.045), (x, y)], "soft"))
        out.append(("poly", oval(x, y, 0.022, 0.022, 20), "hard"))
    noz = curve([(0.985, -0.02), (1.05, -0.075), (1.085, -0.155), (1.13, -0.205), (1.195, -0.195), (1.235, -0.14)], 8)
    out.append(("poly", sh.tube(noz, np.linspace(0.052, 0.034, len(noz))), "part"))
    n = sh.normals(noz)
    for i in range(2, len(noz) - 1, 3):
        out.append(("thin", [noz[i] - n[i] * 0.02, noz[i] + n[i] * 0.02], "line"))
    out.append(("poly", leaf((1.232, -0.145), 80, 0.095, 0.03, tip=0.35), "hard"))
    out.append(("poly", leaf((1.240, -0.150), 38, 0.095, 0.03, tip=-0.35), "hard"))
    return out


def hallucigenia(version=2015):
    """From the side, 3 cm at most. The version is the year of the picture: 1977, 1991 or 2015. The body lies at the same
    height in all, and the blob of 1977 is on the left."""
    out = []
    xs = [0.10 + 0.085 * k for k in range(7)]
    y0 = 0.32
    if version == 1977:
        for k, x in enumerate(xs):
            for d, role in ((0.045, "far"), (-0.03, "hard")):
                out.append(("poly", leaf((x + 0.02, y0 - 0.01), -90 + 240 * d, 0.32, 0.026), role))
        trunk = curve([(0.0, y0 + 0.01), (0.2, y0 + 0.015), (0.5, y0), (0.75, y0 + 0.02), (0.9, y0 + 0.10), (0.97, y0 + 0.17)], 8)
        for x in xs:
            t = curve([(x + 0.02, y0), (x + 0.03, y0 + 0.13), (x + 0.0, y0 + 0.22), (x + 0.035, y0 + 0.29)], 6)
            out.append(("poly", sh.tube(t, np.linspace(0.034, 0.02, len(t))), "part"))
        for x in (0.76, 0.80, 0.84):
            t = curve([(x, y0 + 0.03), (x + 0.02, y0 + 0.12), (x + 0.0, y0 + 0.17)], 5)
            out.append(("poly", sh.tube(t, 0.016), "part"))
        out.append(("poly", sh.tube(trunk, np.linspace(0.075, 0.035, len(trunk))), "body"))
        out.append(("poly", oval(-0.06, y0 + 0.005, 0.095, 0.075), "part"))
        return out
    trunk = curve([(0.02, y0 - 0.005), (0.2, y0 + 0.01), (0.5, y0 + 0.012), (0.70, y0 + 0.0), (0.84, y0 + 0.02), (0.95, y0 + 0.075), (1.03, y0 + 0.075)], 8)
    for d, role in ((0.04, "far"), (0.0, "part")):
        for k in range(7):
            x = 0.045 + 0.095 * k
            t = curve([(x + d, y0), (x + d + 0.02, 0.17), (x + d - 0.005, 0.05), (x + d + 0.02, 0.0)], 6)
            out.append(("poly", sh.tube(t, np.linspace(0.04, 0.024, len(t))), role))
            out.append(("1.6", [t[-1], t[-1] + (0.026, -0.008)], "soft"))
        for k in range(3):
            x = 0.71 + 0.062 * k
            t = curve([(x + d * 0.6, y0 + 0.01 + 0.015 * k), (x + d * 0.6 + 0.02, y0 - 0.09), (x + d * 0.6 + 0.0, y0 - 0.17)], 6)
            out.append(("poly", sh.tube(t, 0.015), role))
    for d, role in ((0.035, "far"), (0.0, "hard")):
        for x in xs:
            out.append(("poly", leaf((x + d, y0 + 0.02), 97 - 300 * d, 0.33, 0.028, tip=0.10), role))
    wide = np.interp(np.linspace(0, 1, len(trunk)), [0, 0.1, 0.65, 0.8, 0.92, 1], [0.05, 0.075, 0.07, 0.042, 0.045, 0.055])
    out.append(("poly", sh.tube(trunk, wide), "body"))
    if version == 1991:
        out.append(("poly", oval(-0.055, y0 - 0.005, 0.095, 0.075), "part"))
    else:
        out.append(("dot", oval(1.005, y0 + 0.088, 0.010, 0.010, 16), "eye"))
        out.append(("thin", [(1.035, y0 + 0.052), (1.058, y0 + 0.064)], "soft"))
    return out


def wiwaxia():
    """From the side: a coat of plates and two rows of long spines."""
    out = []
    dome = curve([(0.0, 0.0), (0.03, 0.14), (0.16, 0.29), (0.38, 0.38), (0.62, 0.37), (0.84, 0.26), (0.97, 0.12), (1.0, 0.0)], 8)
    top = lambda x: np.interp(x, dome[:, 0], dome[:, 1])  # noqa: E731
    for k in range(8):
        x = 0.20 + 0.085 * k
        out.append(("poly", leaf((x, top(x) - 0.03), 112 - 5.5 * k, 0.26 + 0.18 * math.sin(math.pi * (k + 1) / 9), 0.045, tip=0.10), "far"))
    out.append(("poly", np.vstack([dome, [(0.5, -0.02)]]), "body"))
    for j, y in enumerate((0.23, 0.15, 0.07, 0.0)):
        for k in range(11):
            x = 0.09 + 0.085 * k + 0.04 * (j % 2)
            if x < 0.99 and top(x) > y + 0.055:
                out.append(("poly", leaf((x, y + 0.075), -98, 0.085, 0.075), "part"))
    for k in range(8):
        x = 0.16 + 0.088 * k
        out.append(("poly", leaf((x, top(x) - 0.12), 118 - 6.5 * k, 0.30 + 0.20 * math.sin(math.pi * (k + 1) / 9), 0.048, tip=0.08), "hard"))
    return out


def marrella():
    """From above: a wedge for a head, two pairs of long spines, 26 small pieces with limbs."""
    out = []
    u = np.linspace(0, 1, 27)
    for i, v in enumerate(u[1:-1]):
        x = 0.08 + 0.64 * v
        long = np.interp(v, [0, 0.4, 1], [0.05, 0.13, 0.17])
        for s in (1, -1):
            out.append(("thin", [(x, 0.0), (x - 0.02, 0.6 * long * s), (x - 0.055, long * s)], "soft"))
    for s in (1, -1):
        out.append(("1.0", curve([(0.84, 0.02 * s), (0.98, 0.09 * s), (1.14, 0.10 * s), (1.26, 0.17 * s)], 8), "soft"))
        a = curve([(0.80, 0.03 * s), (0.72, 0.19 * s), (0.52, 0.30 * s), (0.24, 0.33 * s), (0.02, 0.27 * s)], 8)
        out.append(("poly", sh.tube(a, np.linspace(0.055, 0.014, len(a))), "hard"))
    out.append(("poly", sh.tube(np.stack([0.06 + 0.70 * u, 0 * u], axis=1), np.interp(u, [0, 0.5, 1], [0.02, 0.065, 0.085])), "body"))
    for v in u[1:-1:2]:
        h = np.interp(v, [0, 0.5, 1], [0.01, 0.03, 0.04])
        out.append(("thin", [(0.06 + 0.70 * v, -h), (0.06 + 0.70 * v, h)], "line"))
    for s in (1, -1):
        b = curve([(0.80, 0.02 * s), (0.66, 0.095 * s), (0.42, 0.125 * s), (0.14, 0.10 * s)], 8)
        out.append(("poly", sh.tube(b, np.linspace(0.05, 0.012, len(b))), "hard"))
    out.append(("poly", curve([(0.70, 0.045), (0.80, 0.085), (0.90, 0.035), (0.90, -0.035), (0.80, -0.085), (0.70, -0.045)], 6, True), "part"))
    return out


def ottoia(line, wide):
    """A worm along a curve that starts at the tail; rings, and a front end with hooks. Points in page units."""
    line = sh.resample(np.asarray(line, float), n=90)
    k = np.linspace(0, 1, 90)
    v = np.interp(k, [0, 0.04, 0.12, 0.84, 0.87, 0.93, 1], [0.35, 0.7, 1.0, 0.92, 0.62, 0.72, 0.34]) * wide
    n = sh.normals(line)
    out = []
    for i in range(78, 89, 2):
        for s in (1, -1):
            r = line[i] + s * n[i] * v[i] * 0.45
            out.append(("1.0", [r, r + s * n[i] * wide * 0.17 - sh.tangents(line)[i] * wide * 0.11], "soft"))
    out.append(("poly", sh.tube(line, v), "body"))
    for i in range(6, 76, 3):
        out.append(("thin", [line[i] - n[i] * v[i] * 0.42, line[i] + n[i] * v[i] * 0.42], "line"))
    return out


def head_shield(width=0.27):
    """The front shield of Naraoia, half round, with its straight side at the left."""
    a = np.linspace(-90, 90, 25)
    p = np.stack([0.38 * np.cos(np.radians(a)), width * np.sin(np.radians(a))], axis=1)
    return p


def naraoia(legs=True, roles=("body", "body", "soft")):
    """From above: two shields without minerals, a joint, one pair of feelers, limbs at both sides."""
    out = []
    if legs:
        for s in (1, -1):
            for k in range(17):
                x = 0.06 + 0.86 * k / 16
                edge = 0.27 * math.sqrt(max(0.0, 1 - ((x - 0.5) / 0.58) ** 2))
                if x > 0.62:
                    edge = 0.27 * math.sqrt(max(0.0, 1 - ((x - 0.62) / 0.38) ** 2))
                out.append(("thin", [(x + 0.02, (edge - 0.05) * s), (x - 0.03, (edge + 0.035) * s), (x - 0.065, (edge + 0.055) * s)], roles[2]))
            out.append(("1.2", curve([(0.95, 0.05 * s), (1.07, 0.13 * s), (1.15, 0.25 * s), (1.27, 0.33 * s)], 8), roles[2]))
    trunk = curve([(0.66, 0.20), (0.60, 0.262), (0.42, 0.278), (0.20, 0.235), (0.045, 0.115), (0.0, 0.0), (0.045, -0.115), (0.20, -0.235), (0.42, -0.278), (0.60, -0.262), (0.66, -0.20)], 6)
    out.append(("poly", trunk, roles[1]))
    out.append(("poly", head_shield() + (0.62, 0), roles[0]))
    out.append(("thin", [(0.10, 0.0), (0.90, 0.0)], roles[2]))
    for k in range(5):
        x = 0.70 + 0.045 * k
        for s in (1, -1):
            out.append(("thin", curve([(x, 0.0), (x + 0.01, 0.07 * s), (x - 0.02, (0.13 - 0.012 * k) * s)], 5), roles[2]))
    return out


def halkieria():
    """From above: broad scales along the back, blades at the sides, spines at the edge, a shell near each end."""
    out = []
    half = lambda x: 0.205 * math.sqrt(max(0.0, 1 - ((x - 0.5) / 0.5) ** 2)) ** 0.8  # noqa: E731
    for s in (1, -1):
        for k in range(24):
            x = 0.03 + 0.93 * k / 23
            out.append(("poly", leaf((x, half(x) * 0.82 * s), (118 - 60 * k / 23 * 0.9) * s, 0.075, 0.016), "hard"))
    out.append(("poly", np.vstack([[(x, half(x) * 0.92) for x in 0.5 - 0.5 * np.cos(np.linspace(0, math.pi, 60))], [(x, -half(x) * 0.92) for x in 0.5 + 0.5 * np.cos(np.linspace(0, math.pi, 60))]]), "body"))
    for s in (1, -1):
        for j, v in enumerate((0.78, 0.60)):
            for k in range(17):
                x = 0.95 - 0.055 * k - 0.0275 * j
                if half(x) > 0.05:
                    out.append(("poly", leaf((x, half(x) * (v - 0.12) * s), 140 * s, 0.082, 0.024), "part"))
        for j, v in enumerate((0.40, 0.24, 0.08)):
            for k in range(13):
                x = 0.93 - 0.07 * k - 0.035 * (j % 2)
                if half(x) > 0.05:
                    out.append(("poly", leaf((x, half(x) * (v - 0.03) * s), 156 * s, 0.072, 0.046), "far"))
    for x, r in ((0.90, 0.062), (0.115, 0.075)):
        out += cap((x, 0.0), r)
    return out


def cap(o, r):
    """A small shell with growth lines round a point near its edge."""
    out = [("poly", oval(o[0], o[1], r, 0.92 * r, 36), "hard")]
    for k in (0.72, 0.46, 0.2):
        out.append(("thin", np.vstack([oval(o[0] - (1 - k) * r * 0.6, o[1], r * k, 0.92 * r * k, 24)] * 1 + [oval(o[0] - (1 - k) * r * 0.6, o[1], r * k, 0.92 * r * k, 24)[:1]]), "soft"))
    return out


def trilobite():
    """From above: a head shield, a trunk of many pieces in three lobes, a tail shield."""
    out = [("poly", oval(0.45, 0.0, 0.42, 0.24, 48), "part")]
    a = np.radians(np.linspace(-108, 108, 31))
    hd = np.stack([0.66 + 0.30 * np.cos(a), 0.31 * np.sin(a)], axis=1)
    out.append(("poly", np.vstack([hd, [(0.63, 0.16), (0.65, 0.0), (0.63, -0.16)]]), "body"))
    out.append(("poly", curve([(0.07, 0.0), (0.2, 0.065), (0.6, 0.085), (0.86, 0.075), (0.90, 0.0), (0.86, -0.075), (0.6, -0.085), (0.2, -0.065)], 6, True), "body"))
    for k in range(9):
        x = 0.15 + 0.055 * k
        h = 0.235 * math.sqrt(1 - ((x - 0.45) / 0.42) ** 2)
        for s in (1, -1):
            out.append(("thin", [(x + 0.02, 0.0), (x + 0.02, 0.07 * s), (x - 0.02, h * s)], "line"))
    for s in (1, -1):
        out.append(("dot", oval(0.74, 0.145 * s, 0.035, 0.022, 16), "eye"))
    return out


def arthropod():
    """A plain Cambrian arthropod from the side: a head shield, a trunk of rings, legs and feelers. No one species."""
    out = []
    for k in range(9):
        x = 0.14 + 0.075 * k
        out.append(("1.3", curve([(x, 0.10), (x + 0.03, 0.05), (x - 0.01, 0.0)], 5), "soft"))
    out.append(("1.1", curve([(0.96, 0.13), (1.08, 0.18), (1.20, 0.15)], 6), "soft"))
    trunk = curve([(0.0, 0.10), (0.15, 0.20), (0.35, 0.26), (0.55, 0.27), (0.70, 0.25)], 8)
    out.append(("poly", np.vstack([trunk, [(0.70, 0.09), (0.02, 0.08)]]), "part"))
    for k in range(8):
        x = 0.10 + 0.07 * k
        out.append(("thin", [(x, 0.085), (x - 0.02, np.interp(x - 0.02, trunk[:, 0], trunk[:, 1]))], "line"))
    out.append(("poly", np.vstack([curve([(0.64, 0.07), (0.62, 0.27), (0.76, 0.31), (0.92, 0.24), (1.0, 0.10)], 8), [(0.97, 0.07)]]), "body"))
    out.append(("dot", oval(0.87, 0.20, 0.022, 0.022, 14), "eye"))
    return out


def velvet_worm():
    out = []
    t = curve([(0.0, 0.11), (0.3, 0.13), (0.7, 0.13), (1.0, 0.13)], 6)
    for k in range(9):
        x = 0.08 + 0.095 * k
        out.append(("poly", sh.tube(np.array([(x, 0.10), (x + 0.005, 0.05), (x + 0.012, 0.0)]), np.array([0.055, 0.045, 0.026])), "part"))
    out.append(("poly", sh.tube(t, np.interp(np.linspace(0, 1, len(t)), [0, 0.1, 0.9, 1], [0.07, 0.12, 0.12, 0.07])), "body"))
    out.append(("1.2", curve([(0.99, 0.16), (1.06, 0.20), (1.12, 0.19)], 6), "soft"))
    out.append(("dot", oval(0.975, 0.15, 0.012, 0.012, 12), "eye"))
    return out


def spider():
    out = []
    for s in (1, -1):
        for a, b in ((38, 0.40), (72, 0.44), (108, 0.44), (142, 0.42)):
            r = math.radians(a)
            k = np.array([0.58 + 0.24 * math.cos(r), 0.24 * math.sin(r) * s])
            e = np.array([0.58 + b * math.cos(r) * 1.05, b * math.sin(r) * s * 0.86])
            out.append(("1.6", curve([(0.58, 0.03 * s), k, e], 6), "soft"))
    out.append(("poly", oval(0.27, 0.0, 0.20, 0.15), "body"))
    out.append(("poly", oval(0.58, 0.0, 0.13, 0.105), "part"))
    return out


def beetle():
    out = []
    for s in (1, -1):
        for x, e in ((0.30, (0.10, 0.36)), (0.52, (0.50, 0.38)), (0.68, (0.86, 0.34))):
            out.append(("1.6", curve([(x, 0.14 * s), ((x + e[0]) / 2 + 0.01, 0.29 * s), (e[0], e[1] * s)], 6), "soft"))
        out.append(("1.1", curve([(0.93, 0.04 * s), (1.03, 0.10 * s), (1.12, 0.17 * s)], 6), "soft"))
    out.append(("poly", oval(0.89, 0.0, 0.085, 0.095), "part"))
    out.append(("poly", oval(0.70, 0.0, 0.14, 0.17), "part"))
    out.append(("poly", oval(0.36, 0.0, 0.34, 0.21), "body"))
    out.append(("thin", [(0.04, 0.0), (0.64, 0.0)], "line"))
    return out


# ------------------------------------------------------------------------------------------------ rock and tools
def slab(c, x0, y0, x1, y1, key, fill=SLAB, rough=0.03, width=0.9):
    """A split piece of rock with an uneven edge."""
    rs = sh.rng("slab", key)
    pts = []
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        a, b = np.array(a, float), np.array(b, float)
        for k in range(5):
            pts.append(a + (b - a) * (k / 5) + rs.uniform(-rough, rough, 2))
    pts = np.array(pts)
    c.polygon(pts - (0, 0.055), fill=tint("muted", 0.35), color="ink", width=width * 0.7)
    c.polygon(pts, fill=fill, color="ink", width=width)
    return pts


def scale_bar(c, x, y, long, words, above=True):
    c.segment((x, y), (x + long, y), color="ink", width=2.0)
    for a in (x, x + long):
        c.segment((a, y - 0.035), (a, y + 0.035), color="ink", width=1.2)
    say(c, x + long / 2, y + (0.12 if above else -0.13), words)


def cross(c, x, y, r=0.045):
    for s in (1, -1):
        c.segment((x - r, y - r * s), (x + r, y + r * s), color="ink", width=1.4)
