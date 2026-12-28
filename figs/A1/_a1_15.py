"""Helpers shared by the figures of A1, Chapter 15, "Ways to live".

Every canvas of the chapter is drawn in inches. The guest of a figure (parasite, larva, belt) is in the accent; hosts and
grown animals are in light tints; algae are in the colour of the chloroplasts. An animal is about one unit long in its own
units and is placed with a middle (x, y) and a scale s."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

LINE = 0.165                       # the distance of two lines of a label, in inches
SKIN = tint("membrane", 0.70)      # a host or a grown animal
SHELL = tint("muted", 0.72)        # plates, shells and tubes
CLEAR = tint("water", 0.86)        # a larva
SEA = tint("water", 0.88)
MUD = tint("membrane", 0.55)
ROCK = tint("muted", 0.60)
GUEST = "accent"
ALGA = "plastid"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def lead(c, *pts, width=0.6):
    """A thin line from a label to its thing."""
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def fan(c, x, y, r, lo=25, hi=155, n=6, curl=0.35, color="ink", width=1.0):
    """Curled limbs or tentacles that open upward from (x, y)."""
    for k, a in enumerate(np.linspace(lo, hi, n)):
        side = 1 if a < 90 else -1
        p, q = polar(x, y, 0.6 * r, a), polar(x, y, r, a - side * curl * 40)
        c.spline([(x, y), p, q], color=color, width=width, cap="round")


def sun(c, x, y, r=0.1):
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    for a in range(0, 360, 45):
        c.segment(polar(x, y, 1.35 * r, a), polar(x, y, 1.9 * r, a), color="ink", width=0.8)


def sea(c, x0, x1, y, high=0.035, waves=6, color="muted", width=1.0):
    """The surface of the sea as a wavy line."""
    x = np.linspace(x0, x1, 40 * waves // 4)
    c.path(np.stack([x, y + high * np.sin((x - x0) / (x1 - x0) * 2 * math.pi * waves)], axis=1), color=color, width=width)


# ------------------------------------------------------------------------------------------------ barnacles
def barnacle(c, x, y, s, limbs=True, color="ink", width=0.8, limb_width=1.0):
    """An acorn barnacle from the side; (x, y) is the middle of its base and s is its width."""
    if limbs:
        fan(c, x, y + 0.42 * s, 0.52 * s, lo=30, hi=150, n=6, width=limb_width)
    c.polygon(at([(-0.5, 0), (-0.40, 0.18), (-0.19, 0.46), (0.19, 0.46), (0.40, 0.18), (0.5, 0)], x, y, s), fill=SHELL, color=color, width=width)
    for p in ([(-0.24, 0), (-0.09, 0.46)], [(0.24, 0), (0.09, 0.46)], [(-0.19, 0.46), (0, 0.38), (0.19, 0.46)]):
        c.path(at(p, x, y, s), color=color, width=width * 0.8)


def cypris(c, x, y, s, angle=0.0, mirror=False, fill=CLEAR, legs=True, width=0.8):
    """The last larva of a barnacle, feelers to the right: a smooth case, two feelers in front, six pairs of limbs behind."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    if legs:
        for k in range(6):
            u = -0.36 + 0.085 * k
            c.spline(p([(u, -0.12), (u - 0.05, -0.27), (u - 0.13, -0.36)]), color="ink", width=width, cap="round")
    for v in (0.0, 0.09):
        c.spline(p([(0.30 - v, -0.12), (0.40 - v, -0.25), (0.47 - v, -0.38)]), color="ink", width=width * 1.5, cap="round")
        c.polygon(oval(*p([(0.48 - v, -0.40)])[0], 0.035 * s, 0.025 * s, n=16), fill="ink", color=None)
    c.spline(p([(0.50, -0.02), (0.36, 0.17), (0.05, 0.24), (-0.28, 0.17), (-0.50, 0.0), (-0.30, -0.13), (0.0, -0.17), (0.32, -0.14)]), closed=True, fill=fill, color="ink", width=width)
    c.circle(p([(0.26, 0.02)])[0], 0.035 * s, fill="ink", color=None, n=16)


def nauplius(c, x, y, s, fill=CLEAR, width=0.8):
    """The first larva of a barnacle from above, head up: a shield with two horns and three pairs of bristly limbs."""
    for m in (-1, 1):
        for a, b in (((0.14, 0.22), (0.44, 0.46)), ((0.2, 0.08), (0.56, 0.12)), ((0.17, -0.06), (0.48, -0.26))):
            c.segment(*at([(m * a[0], a[1]), (m * b[0], b[1])], x, y, s), color="ink", width=width * 1.5)
            d = np.subtract(b, a)
            nrm = np.array([-d[1], d[0]]) / np.hypot(*d)
            for t in (0.45, 0.65, 0.85, 1.0):
                q = np.array(a) + t * d
                e = q + 0.09 * nrm * (-1) + 0.06 * d / np.hypot(*d)
                c.segment(*at([(m * q[0], q[1]), (m * e[0], e[1])], x, y, s), color="ink", width=0.5)
    c.polygon(at([(-0.30, 0.42), (-0.16, 0.32), (0.16, 0.32), (0.30, 0.42), (0.25, 0.10), (0.12, -0.22), (0.0, -0.56), (-0.12, -0.22), (-0.25, 0.10)], x, y, s), fill=fill, color="ink", width=width)
    c.circle(at([(0, 0.2)], x, y, s)[0], 0.035 * s, fill="ink", color=None, n=16)


# ------------------------------------------------------------------------------------------------ the crab from below
LEGS = ([(0.36, 0.10), (0.62, 0.22), (0.78, 0.02)], [(0.38, 0.0), (0.68, 0.04), (0.82, -0.20)], [(0.36, -0.10), (0.62, -0.14), (0.74, -0.40)], [(0.28, -0.20), (0.46, -0.34), (0.50, -0.56)])
CLAW = [(0.30, 0.20), (0.52, 0.40), (0.44, 0.58)]


def crab_below(c, x, y, s, sac=True, roots=False, width=0.8):
    """A shore crab from below, head up. The sac sits under the folded tail; the roots run into all legs."""
    def p(pts, m=1):
        return at([(m * a, b) for a, b in pts], x, y, s)
    for m in (-1, 1):
        for leg in LEGS:
            q = sh.spline(p(leg, m), n=8)
            c.polygon(sh.tube(q, np.linspace(0.105, 0.03, len(q)) * s), fill=SKIN, color="ink", width=width * 0.8)
        q = sh.spline(p(CLAW, m), n=8)
        c.polygon(sh.tube(q, np.linspace(0.11, 0.12, len(q)) * s), fill=SKIN, color="ink", width=width * 0.8)
        c.polygon(p([(0.50, 0.55), (0.47, 0.78), (0.37, 0.90), (0.40, 0.70), (0.36, 0.86), (0.29, 0.78), (0.34, 0.58)], m), fill=SKIN, color="ink", width=width * 0.8)
    c.spline(p([(0, 0.36), (0.22, 0.34), (0.44, 0.22), (0.40, -0.06), (0.24, -0.30), (0, -0.34), (-0.24, -0.30), (-0.40, -0.06), (-0.44, 0.22), (-0.22, 0.34)]), closed=True, fill=SKIN, color="ink", width=width)
    if not roots:
        for m in (-1, 1):
            for a in ([(0.10, 0.12), (0.33, 0.16)], [(0.12, 0.02), (0.35, 0.02)], [(0.13, -0.08), (0.31, -0.11)]):
                c.segment(*p(a, m), color="muted", width=0.6)
    if roots:
        for m in (-1, 1):
            for leg in LEGS:
                c.spline(p([(0, -0.10), (0.18 + 0.05 * leg[0][1], leg[0][1] * 0.8 - 0.02), leg[0], leg[1], np.add(leg[1], leg[2]) / 2], m), color=GUEST, width=1.3, cap="round")
            c.spline(p([(0, -0.08), (0.16, 0.16), CLAW[0], CLAW[1]], m), color=GUEST, width=1.3, cap="round")
            c.spline(p([(0, -0.08), (0.05, 0.14), (0.12, 0.28)], m), color=GUEST, width=1.0, cap="round")
    if sac:
        c.polygon(p(oval(0, -0.20, 0.20, 0.145)), fill=GUEST, color="ink", width=width)
        c.polygon(p([(-0.10, -0.36), (-0.12, -0.28), (0.0, -0.20), (0.12, -0.28), (0.10, -0.36)]), fill=SKIN, color="ink", width=width)
    else:
        c.polygon(p([(-0.13, -0.33), (-0.10, -0.12), (0, 0.04), (0.10, -0.12), (0.13, -0.33)]), fill=SKIN, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ snail, fish, bird and fluke
def hornsnail(c, x, y, s, fill=SHELL, width=0.8, body=True):
    """A tall pointed snail that creeps to the right; (x, y) is on the ground under its middle, s is the length of the shell."""
    if body:
        c.spline(at([(-0.10, 0.0), (0.62, 0.0), (0.70, 0.08), (0.58, 0.16), (0.30, 0.20), (0.05, 0.12)], x, y, s), closed=True, fill=SKIN, color="ink", width=width)
        for u in (0.60, 0.66):
            c.segment(*at([(u, 0.12), (u + 0.08, 0.24)], x, y, s), color="ink", width=width)
    a = np.array([-0.62, 0.42])
    b = np.array([0.36, 0.14])
    d = (b - a) / np.hypot(*(b - a))
    nr = np.array([-d[1], d[0]])
    cuts = [0.0, 0.16, 0.34, 0.54, 0.78, 1.0]
    up, lo = [a], [a]
    for u, v in zip(cuts[:-1], cuts[1:], strict=True):
        t = np.linspace(u, v, 7)[1:]
        r = 0.20 * t + 0.035 * np.sin(np.pi * (t - u) / (v - u))
        up += list(a + np.outer(t, b - a) + np.outer(r, nr))
        lo += list(a + np.outer(t, b - a) - np.outer(r, nr))
    c.polygon(at(up + lo[::-1], x, y, s), fill=fill, color="ink", width=width)
    for t in cuts[1:-1]:
        q = a + t * (b - a)
        c.spline(at([q + 0.2 * t * nr, q + 0.05 * d, q - 0.2 * t * nr], x, y, s), color="ink", width=width * 0.7)
    return lambda t, v: at([a + t * (b - a) + 0.2 * t * v * nr], x, y, s)[0]


def swimmer(c, x, y, s, angle=0.0, color=GUEST):
    """A tailed young fluke, s long, head to the right."""
    c.spline(at([(-0.02, 0), (-0.25, 0.10), (-0.42, -0.08), (-0.62, 0.05)], x, y, s, angle), color=color, width=0.9, cap="round")
    c.polygon(at(oval(0.18, 0, 0.21, 0.13, n=20), x, y, s, angle), fill=color, color=None)


def killifish(c, x, y, s, cysts=True, angle=0.0, mirror=False, width=0.8, fill=SKIN, eye=True):
    """A small slender fish, head to the right, s long."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    c.polygon(p([(-0.34, 0.05), (-0.50, 0.13), (-0.50, -0.13), (-0.34, -0.05)]), fill=fill, color="ink", width=width * 0.8)
    for f in ([(-0.02, 0.11), (-0.10, 0.22), (-0.22, 0.17), (-0.18, 0.09)], [(-0.06, -0.10), (-0.14, -0.20), (-0.24, -0.15), (-0.20, -0.08)]):
        c.polygon(p(f), fill=fill, color="ink", width=width * 0.8)
    c.spline(p([(0.50, 0.0), (0.40, 0.075), (0.20, 0.125), (0.0, 0.13), (-0.22, 0.085), (-0.36, 0.05), (-0.36, -0.05), (-0.22, -0.085), (0.0, -0.13), (0.20, -0.125), (0.40, -0.075)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.24, 0.10), (0.20, 0.0), (0.24, -0.10)]), color="ink", width=width * 0.7)
    c.polygon(p([(0.12, 0.02), (0.0, 0.05), (0.0, -0.05)]), fill="white", color="ink", width=width * 0.6)
    if eye:
        c.circle(p([(0.38, 0.005)])[0], 0.028 * s, fill="white", color="ink", width=width * 0.8, n=20)
    if cysts:
        for u, v in ((0.30, 0.062), (0.335, 0.045), (0.265, 0.075), (0.30, 0.035), (0.265, 0.045)):
            c.circle(p([(u, v)])[0], max(0.012 * s, 0.011), fill=GUEST, color=None, n=12)


def heron(c, x, y, s, width=0.8, legs=1.0, fish=False, fill=tint("muted", 0.80)):
    """A long-legged bird that looks to the right; (x, y) is the middle of the body and s is the height of the bird."""
    def p(pts):
        return at(pts, x, y, s)
    for u in (-0.03, 0.05):
        c.path(p([(u, -0.10), (u + 0.02, -0.10 - 0.18 * legs), (u, -0.10 - 0.40 * legs), (u + 0.08, -0.10 - 0.40 * legs)]), color="ink", width=1.2)
    neck = sh.spline(p([(0.12, 0.03), (0.21, 0.13), (0.13, 0.25), (0.14, 0.37), (0.21, 0.41)]), n=8)
    c.polygon(sh.tube(neck, np.linspace(0.10, 0.05, len(neck)) * s), fill=fill, color="ink", width=width)
    c.spline(p([(0.18, 0.02), (0.10, 0.10), (-0.08, 0.09), (-0.30, -0.06), (-0.10, -0.12), (0.08, -0.11)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.06, 0.06), (-0.10, 0.0), (-0.26, -0.055)]), color="ink", width=width * 0.7)
    c.polygon(p([(0.25, 0.445), (0.46, 0.395), (0.25, 0.375)]), fill="white", color="ink", width=width)
    c.polygon(p(oval(0.205, 0.41, 0.06, 0.042)), fill=fill, color="ink", width=width)
    c.path(p([(0.17, 0.44), (0.05, 0.42)]), color="ink", width=1.2)
    c.circle(p([(0.225, 0.42)])[0], 0.011 * s, fill="ink", color=None, n=12)
    if fish:
        killifish(c, *p([(0.44, 0.39)])[0], 0.26 * s, cysts=False, angle=78, width=width * 0.7, eye=False)


# ------------------------------------------------------------------------------------------------ worms and clams
def greenworm(c, x, y, s, dots=60, angle=0.0, wide=0.2, fill="white", seed=3, r=0.013, mirror=False, width=0.8):
    """A small flat acoel seen from above, head to the right, with algae as dots."""
    p = at(sh.spline(np.array([(0.50, 0.0), (0.42, 0.42 * wide), (0.1, 0.50 * wide), (-0.25, 0.40 * wide), (-0.50, 0.05 * wide), (-0.25, -0.40 * wide), (0.1, -0.50 * wide), (0.42, -0.42 * wide)]), 8, closed=True), x, y, s, angle, mirror)
    c.polygon(p, fill=fill, color="ink", width=width)
    g = np.random.default_rng(seed)
    pts = []
    while len(pts) < dots:
        u, v = g.uniform(-0.42, 0.44), g.uniform(-0.5, 0.5) * wide
        if abs(v) < 0.40 * wide * (1 - 0.75 * max(0.0, -u - 0.05) / 0.4) - r * 0.4 and all((u - a) ** 2 + (v - b) ** 2 > (1.9 * r) ** 2 for a, b in pts[-400:]):
            pts.append((u, v))
        elif g.random() < 0.0004:
            break
    for q in at(pts, x, y, s, angle, mirror) if pts else []:
        c.circle(q, r * s, fill=ALGA, color=None, n=10)
    return pts


def clam(c, x, y, s, siphon=0.9, fill=SHELL, width=0.8):
    """A gaper in the mud, its tube up; (x, y) is the middle of the shell and siphon is the length of the tube."""
    q = np.array([(x, y + 0.25 * s), (x + 0.02 * s, y + 0.25 * s + siphon / 2), (x, y + 0.25 * s + siphon)])
    t = sh.spline(q, n=8)
    c.polygon(sh.tube(t, np.linspace(0.24, 0.16, len(t)) * s), fill=SKIN, color="ink", width=width)
    c.segment(t[2], t[-1], color="ink", width=0.5)
    pts = at([(0.0, 0.48), (0.24, 0.38), (0.33, 0.05), (0.24, -0.32), (0.0, -0.48), (-0.24, -0.34), (-0.36, 0.02), (-0.25, 0.38)], x, y, s)
    c.spline(pts, closed=True, fill=fill, color="ink", width=width)
    for k in (0.75, 0.5):
        c.spline(at([(0.33 * k, 0.05), (0.24 * k, -0.32 * k), (0.0, -0.48 * k), (-0.24 * k, -0.34 * k), (-0.36 * k, 0.02)], x, y, s), color="ink", width=width * 0.6)


def veliger(c, x, y, s, fill=CLEAR, width=0.8, coil=False):
    """The later larva of a mollusc: a round sail with hairs above, a shell below."""
    for a in np.linspace(-15, 195, 27):
        c.segment(polar(x, y + 0.12 * s, 0.30 * s, a) * [1, 1], polar(x, y + 0.12 * s, 0.46 * s, a), color=GUEST, width=0.8)
    c.polygon(oval(x, y + 0.16 * s, 0.34 * s, 0.20 * s), fill=fill, color="ink", width=width)
    if coil:
        c.spline(at([(-0.22, 0.05), (0.24, 0.05), (0.32, -0.16), (0.16, -0.40), (-0.12, -0.42), (-0.32, -0.20)], x, y, s), closed=True, fill=SHELL, color="ink", width=width)
        t = np.linspace(0, 3.4 * math.pi, 50)
        r = 0.18 * (1 - t / (4.2 * math.pi))
        c.path(at(np.stack([-0.05 + r * np.cos(t - 0.4), -0.21 + r * np.sin(t - 0.4)], axis=1), x, y, s), color="ink", width=width * 0.8)
    else:
        c.spline(at([(-0.24, 0.06), (0.0, 0.09), (0.24, 0.06), (0.33, -0.16), (0.16, -0.40), (-0.16, -0.40), (-0.33, -0.16)], x, y, s), closed=True, fill=SHELL, color="ink", width=width)
        c.segment(*at([(0, 0.08), (0, -0.42)], x, y, s), color="ink", width=width * 0.7)


TOP_SHAPE = [(0.0, 0.50), (0.24, 0.42), (0.42, 0.14), (0.40, 0.02), (0.24, -0.22), (0.07, -0.46), (0.0, -0.50)]


def belt(c, x, y, a, b, long, n=15, front=True, color=GUEST, width=1.0):
    """A belt of cilia round a body: the front half of an ellipse with the half axes a, b, and hairs that hang and sweep."""
    t = np.linspace(math.pi, 2 * math.pi, 40)
    c.path(np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1), color=color, width=2.4 * width)
    for k in np.linspace(math.pi, 2 * math.pi, n):
        u = math.cos(k)
        c.segment((x + a * u, y + b * math.sin(k)), (x + a * u + long * u * 0.95, y + b * math.sin(k) - long * (0.35 + 0.35 * (1 - abs(u)))), color=color, width=width)


def trochophore(c, x, y, s, fill=CLEAR, width=0.9, gut=True, belts=3, tuft=True, hair=1.0):
    """A larva like a spinning top, s high, the mouth at its right side."""
    half = sh.spline(TOP_SHAPE, 8)
    out = np.vstack([half, (half * [-1, 1])[::-1][1:-1]])
    if tuft:
        for u in (-0.05, -0.017, 0.017, 0.05):
            c.segment(*at([(u * 0.5, 0.49), (u * 1.6, 0.70)], x, y, s), color="ink", width=0.8 * hair)
    c.polygon(at(out, x, y, s), fill=fill, color="ink", width=width)
    if gut:
        g = sh.spline(at([(0.36, -0.07), (0.18, -0.03), (0.02, 0.0), (-0.05, -0.16), (-0.01, -0.32), (0.0, -0.49)], x, y, s), n=8)
        t = np.linspace(0, 1, len(g))
        c.polygon(sh.tube(g, (0.055 + 0.16 * np.exp(-((t - 0.52) / 0.17) ** 2)) * s), fill=tint("muted", 0.60), color="ink", width=width * 0.7)
    belt(c, x, y + 0.11 * s, 0.425 * s, 0.07 * s, 0.13 * s, width=hair)
    if belts > 1:
        belt(c, x, y - 0.16 * s, 0.305 * s, 0.05 * s, 0.07 * s, n=11, width=0.7 * hair)
    if belts > 2:
        belt(c, x, y - 0.39 * s, 0.135 * s, 0.025 * s, 0.07 * s, n=7, width=0.7 * hair)


def tubeworm(c, x, y, s, width=0.8):
    """A keel worm: a white tube of lime on a stone, with its crown out at the right end; s is the length of the tube."""
    pts = sh.spline(at([(-0.5, 0.07), (-0.28, 0.12), (-0.05, 0.08), (0.18, 0.12), (0.40, 0.28)], x, y, s), n=10)
    end = pts[-1]
    for a in np.linspace(5, 105, 9):
        q = polar(*end, 0.30 * s, a)
        c.spline([end, polar(*end, 0.17 * s, a + 5), q], color="ink", width=1.0, cap="round")
    c.polygon(sh.tube(pts, np.linspace(0.05, 0.18, len(pts)) * s), fill="white", color="ink", width=width)
    c.path(pts[4:-4] + np.array([0, 0.018 * s]), color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ colonies
def boxes(c, x, y, n, bw, bh, up=(), fill=SKIN, width=0.8, reach=0.2, lean=0.0):
    """A twig of a bryozoan with two rows of n boxes, from (x, y) up; `up` are the boxes (row, k) with a ring of tentacles."""
    tops = {}
    for k in range(n):
        for m in (-1, 1):
            y0 = y + k * bh + (0.5 * bh if m > 0 else 0)
            xa, xb = x, x + m * bw
            if (m, k) in up:
                q = np.array([x + m * bw * 0.92, y0 + bh * 0.80])
                fan(c, *q, reach, lo=(5 if m > 0 else 80), hi=(100 if m > 0 else 175), n=7, curl=0.0, color="ink", width=0.9)
                tops[(m, k)] = q
            c.spline([(xa, y0), (xb * 0.85 + xa * 0.15, y0 + 0.02), (xb, y0 + 0.45 * bh), (xb, y0 + 0.92 * bh), (xb * 0.6 + xa * 0.4, y0 + bh), (xa, y0 + bh)], closed=True, fill=fill, color="ink", width=width)
    return tops


def flower(c, x, y, r, n=8, fill=SKIN, turn=0.0, width=0.7):
    """A star of n members of Botryllus round one common opening."""
    for k in range(n):
        a = turn + 360 / n * k
        q = sh.spline([polar(x, y, 0.16 * r, a), polar(x, y, 0.55 * r, a + 15), polar(x, y, 0.93 * r, a + 9), polar(x, y, 1.0 * r, a), polar(x, y, 0.93 * r, a - 9), polar(x, y, 0.55 * r, a - 15)], 6, closed=True)
        c.polygon(q, fill=fill, color="ink", width=width)
        c.circle(polar(x, y, 0.80 * r, a), 0.055 * r, fill="ink", color=None, n=10)
    c.circle((x, y), 0.13 * r, fill="white", color="ink", width=width, n=20)


def mark_tree(c, x, y):
    """A small tree with four tips, two of them marked."""
    ys = [y + 0.18, y + 0.06, y - 0.06, y - 0.18]
    c.path([(x + 0.12, ys[0]), (x + 0.0, ys[0]), (x + 0.0, ys[1]), (x + 0.12, ys[1])], color="ink", width=1.0)
    c.path([(x + 0.12, ys[2]), (x + 0.0, ys[2]), (x + 0.0, ys[3]), (x + 0.12, ys[3])], color="ink", width=1.0)
    c.path([(x, y + 0.12), (x - 0.13, y + 0.12), (x - 0.13, y - 0.12), (x, y - 0.12)], color="ink", width=1.0)
    c.segment((x - 0.24, y), (x - 0.13, y), color="ink", width=1.0)
    for k, one in enumerate(ys):
        c.circle((x + 0.17, one), 0.042, fill=GUEST if k in (0, 3) else "white", color="ink", width=0.7, n=20)
