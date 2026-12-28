"""Shared helpers for the figures of A1, Chapter 14, Fishes to mammals. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. An animal looks to the right. `s` is its length. In the figures with limbs
one colour keeps one meaning: ONE the single bone of the upper arm, TWO the two bones after it, MANY the small bones,
DIGIT the digits. Fin rays are thin grey lines."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
LINE = 0.165                    # the distance of two lines of one label
GREY = tint("ink", 0.42)
SKIN = tint("membrane", 0.72)
CLEAR = tint("water", 0.86)
MUD = tint("muted", 0.72)
BONE = tint("muted", 0.86)
ONE, TWO, MANY, DIGIT = "series1", "series2", "series3", "series4"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def line(c, *pts, color="ink", width=1.6, dash="solid"):
    c.path(list(pts), color=color, width=width, dash=dash)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    """Points of a unit drawing moved to (x, y) on the page."""
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def bone(c, p, q, wide, color, width=0.6, end=1.35):
    """A bone from p to q that is a little thicker at both ends."""
    p, q = np.array(p, float), np.array(q, float)
    k = np.linspace(0, 1, 13)
    shape = 1 + (end - 1) * np.abs(2 * k - 1) ** 3
    c.polygon(sh.tube(p + (q - p) * k[:, None], wide * shape), fill=fill_of(color), color="ink", width=width)


def fill_of(color):
    return tint(color, 0.45) if str(color).startswith("series") else color


def bar(c, x, y, half=0.11, color="accent"):
    c.polygon([(x - half, y - 0.036), (x + half, y - 0.036), (x + half, y + 0.036), (x - half, y + 0.036)], fill=color, color=color, width=1.0)


def hot(c, x, y, r=0.075):
    """The mark for heat made inside."""
    c.circle((x, y), r, fill="white", color="accent", width=2.0, n=36)
    c.circle((x, y), 0.45 * r, fill="accent", color=None, n=24)


# ------------------------------------------------------------------------------------------------ the mudskipper
def mudskipper(c, x, y, s, lift=0.0, tip=(0.66, 0.0), air=False, spots=False, width=0.9, raise_fan=0.0, fin="accent"):
    """A mudskipper from the side. (x, y) is the root of its tail fin on the ground, s the length without that fin. lift
    raises the front of the body, tip is the place of the fan of the front fin, both as shares of s."""
    q = lambda pts: np.asarray(pts, float) * s + np.array([x, y])  # noqa: E731
    u = np.linspace(0, 1, 40)
    half = np.interp(u, [0, 0.2, 0.45, 0.62, 0.78, 0.9, 0.97, 1.0], [0.032, 0.05, 0.075, 0.085, 0.09, 0.088, 0.07, 0.045])
    up = lift * np.clip((u - 0.1) / 0.75, 0, 1.12) ** 1.4
    mid = np.stack([u, half + up + 0.004], axis=1)
    mid[-5:, 1] -= np.array([0.0, 0.002, 0.006, 0.012, 0.018])
    at = lambda v, over=0.0: np.array([v, np.interp(v, u, mid[:, 1]) + over * np.interp(v, u, half)])  # noqa: E731
    pale = tint("membrane", 0.86)
    # fins of the back and the tail
    c.polygon(q(curve([at(0.03, 0.9), (-0.08, 0.10), (-0.18, 0.105), (-0.24, 0.055), (-0.2, 0.008), (-0.08, 0.004), at(0.03, -0.9)])), fill=pale, color="ink", width=width * 0.8)
    for v in (0.03, 0.055, 0.08):
        c.path(q([at(0.0, 0.0), (-0.19, v)]), color="ink", width=width * 0.4)
    c.polygon(q(curve([at(0.22, 0.8), at(0.2, 0.8) + (0, 0.075), at(0.32, 0.8) + (0, 0.085), at(0.46, 0.8) + (0, 0.075), at(0.47, 0.8)], n=8)), fill=pale, color="ink", width=width * 0.8)
    c.polygon(q(curve([at(0.55, 0.8), at(0.5, 0.8) + (0, 0.115), at(0.56, 0.8) + (0, 0.15), at(0.66, 0.8) + (0, 0.11), at(0.72, 0.8)], n=8)), fill=pale, color="ink", width=width * 0.8)
    for a, b, h in ((0.27, 0.26, 0.078), (0.33, 0.33, 0.082), (0.4, 0.41, 0.076), (0.6, 0.55, 0.13), (0.64, 0.61, 0.12), (0.68, 0.66, 0.1)):
        c.path(q([at(a, 0.8), at(b, 0.8) + (0, h)]), color="ink", width=width * 0.4)
    body = sh.tube(mid, 2 * half)
    eyes = [oval(*(at(0.86, 1.12)), 0.036, 0.036), oval(*(at(0.925, 1.08)), 0.034, 0.034)]
    c.polygon(q(sh.union([body, *eyes], grain=0.006)), fill=SKIN, color="ink", width=width)
    for e in (at(0.868, 1.2), at(0.932, 1.17)):
        c.circle(q([e])[0], 0.016 * s, fill="ink", color=None, n=20)
    c.spline(q([at(0.995, -0.35), at(0.95, -0.42), at(0.9, -0.3)]), color="ink", width=width * 0.7)
    c.spline(q([at(0.79, 0.45), at(0.765, 0.0), at(0.785, -0.5)]), color="ink", width=width * 0.7)
    if spots:
        for a, b in ((0.1, 0.3), (0.17, -0.2), (0.24, 0.35), (0.31, -0.1), (0.36, 0.5), (0.42, 0.05), (0.5, 0.5), (0.54, -0.05), (0.6, 0.45), (0.65, 0.05), (0.71, 0.55), (0.83, 0.1), (0.84, 0.6), (0.9, 0.3)):
            c.circle(q([at(a, b)])[0], 0.0085 * s, fill="accent", color=None, n=16)
    # the front fin: a short arm and a fan
    root, tip = at(0.735, -0.35), np.array(tip, float)
    d = tip - root
    bend = root + 0.42 * d + np.array([0.0, 0.03 if not air else 0.0])
    arm = sh.tube(np.stack([root, bend]), np.array([0.088, 0.07]))
    e = tip - bend
    long = math.hypot(*e)
    base = math.degrees(math.atan2(e[1], e[0]))
    fan = [bend]
    rays = []
    for k in np.linspace(-42, 42, 9):
        a = math.radians(base + k)
        p = bend + long * np.array([math.cos(a), math.sin(a)]) * (1 - 0.0022 * abs(k))
        if not air:
            p[1] = max(p[1], 0.0)
        fan.append(p)
        rays.append(p)
    c.polygon(q(fan), fill=tint(fin, 0.6), color="ink", width=width * 0.8)
    for p in rays[1:-1:1]:
        c.path(q([bend, p]), color="ink", width=width * 0.4)
    c.polygon(q(arm), fill=tint(fin, 0.6), color="ink", width=width * 0.8)
    return q([bend])[0], q([tip])[0]


# ------------------------------------------------------------------------------------------------ swimmers (outlines, length 1)
TUNA = [(0.10, 0.012), (0.25, 0.055), (0.42, 0.115), (0.62, 0.135), (0.80, 0.10), (0.93, 0.045), (1.0, 0.0), (0.93, -0.05), (0.80, -0.095), (0.62, -0.125), (0.42, -0.105), (0.25, -0.05), (0.10, -0.012)]
ICHTHYO = [(0.08, -0.02), (0.22, 0.045), (0.40, 0.105), (0.58, 0.12), (0.72, 0.09), (0.80, 0.055), (0.90, 0.022), (1.0, 0.004), (1.0, -0.012), (0.90, -0.022), (0.79, -0.045), (0.70, -0.085), (0.56, -0.11), (0.40, -0.09), (0.22, -0.045), (0.10, -0.05)]
DOLPHIN = [(0.06, 0.012), (0.22, 0.05), (0.42, 0.105), (0.60, 0.115), (0.76, 0.095), (0.86, 0.07), (0.905, 0.028), (0.95, 0.018), (1.0, 0.012), (1.0, -0.012), (0.93, -0.028), (0.84, -0.055), (0.70, -0.095), (0.52, -0.11), (0.34, -0.075), (0.18, -0.03), (0.06, -0.008)]


def dolphin(c, x, y, s, fill=SKIN, color="ink", width=0.9, flip=False, eye="ink", flipper=True):
    q = lambda pts: put(pts, x, y, s, 0, flip)  # noqa: E731
    fluke = curve([(0.09, 0.012), (0.03, 0.022), (-0.045, 0.024), (-0.02, 0.0), (-0.045, -0.016), (0.03, -0.014), (0.09, -0.008)], closed=True)
    back = curve([(0.56, 0.10), (0.50, 0.15), (0.425, 0.19), (0.43, 0.14), (0.44, 0.09)])
    if flipper:
        c.polygon(q(curve([(0.74, -0.075), (0.70, -0.13), (0.615, -0.19), (0.62, -0.13), (0.665, -0.08)], closed=True)), fill=fill, color=color, width=width)
    c.polygon(q(sh.union([curve(DOLPHIN, closed=True), fluke, back], grain=0.004)), fill=fill, color=color, width=width)
    c.circle(q([(0.835, 0.018)])[0], 0.011 * s, fill=eye, color=None, n=20)
    c.spline(q([(0.985, 0.0), (0.92, -0.004), (0.87, -0.012)]), color=eye, width=width * 0.7)


# ------------------------------------------------------------------------------------------------ silhouettes for the trees
FLAT = {
    "salmon": dict(at=0.17, body=[[(0.12, 0.17), (0.3, 0.235), (0.55, 0.275), (0.78, 0.25), (0.93, 0.19), (0.985, 0.15), (0.92, 0.115), (0.75, 0.065), (0.5, 0.05), (0.28, 0.1), (0.12, 0.14)]],
                   fins=[[(0.15, 0.155), (0.0, 0.29), (0.035, 0.155), (0.0, 0.02)], [(0.45, 0.25), (0.44, 0.36), (0.58, 0.26)], [(0.24, 0.2), (0.2, 0.245), (0.28, 0.21)],
                         [(0.32, 0.1), (0.25, 0.0), (0.4, 0.08)], [(0.52, 0.07), (0.46, 0.0), (0.58, 0.07)], [(0.76, 0.09), (0.67, 0.02), (0.79, 0.075)]], eye=(0.89, 0.18, 0.014)),
    "lamprey": dict(body=[], tube=[[(0.0, 0.2), (0.16, 0.12), (0.34, 0.1), (0.52, 0.19), (0.7, 0.24), (0.86, 0.2), (0.97, 0.18)], [0.02, 0.055, 0.075, 0.085, 0.09, 0.09, 0.075]],
                    fins=[[(0.3, 0.12), (0.36, 0.2), (0.46, 0.18)], [(0.02, 0.24), (0.12, 0.215), (0.24, 0.13), (0.1, 0.09), (0.02, 0.14)]], eye=(0.885, 0.205, 0.012),
                    dots=[(0.845, 0.2), (0.81, 0.203), (0.775, 0.206), (0.74, 0.208)]),
    "shark": dict(body=[[(0.1, 0.17), (0.3, 0.23), (0.52, 0.27), (0.75, 0.25), (0.92, 0.2), (0.995, 0.17), (0.93, 0.13), (0.75, 0.1), (0.5, 0.09), (0.28, 0.12), (0.1, 0.145)]],
                  fins=[[(0.14, 0.15), (-0.03, 0.34), (0.03, 0.17), (0.0, 0.05)], [(0.44, 0.24), (0.42, 0.4), (0.6, 0.26)], [(0.2, 0.18), (0.17, 0.24), (0.26, 0.2)],
                        [(0.6, 0.12), (0.45, -0.02), (0.72, 0.12)], [(0.3, 0.13), (0.24, 0.05), (0.38, 0.12)]], eye=(0.9, 0.185, 0.012),
                  strokes=[[(0.74, 0.2), (0.735, 0.155)], [(0.77, 0.2), (0.765, 0.155)], [(0.71, 0.2), (0.705, 0.155)]]),
    "coelacanth": dict(body=[[(0.0, 0.18), (0.05, 0.21), (0.2, 0.25), (0.4, 0.3), (0.62, 0.32), (0.82, 0.28), (0.95, 0.21), (0.98, 0.16), (0.9, 0.11), (0.7, 0.07), (0.45, 0.07), (0.22, 0.11), (0.05, 0.15)]],
                       fins=[curve([(0.22, 0.24), (0.12, 0.32), (0.02, 0.31), (-0.02, 0.18), (0.02, 0.05), (0.12, 0.04), (0.22, 0.12)], n=6), [(0.6, 0.31), (0.54, 0.44), (0.7, 0.3)],
                             curve([(0.45, 0.29), (0.38, 0.4), (0.31, 0.37), (0.36, 0.28)], n=6), curve([(0.42, 0.09), (0.36, -0.03), (0.28, 0.0), (0.33, 0.1)], n=6),
                             curve([(0.62, 0.09), (0.55, -0.03), (0.47, 0.0), (0.53, 0.09)], n=6), curve([(0.78, 0.13), (0.7, 0.0), (0.61, 0.03), (0.7, 0.13)], n=6)], eye=(0.89, 0.22, 0.015)),
    "lungfish": dict(body=[[(-0.04, 0.13), (0.06, 0.2), (0.25, 0.24), (0.5, 0.25), (0.75, 0.24), (0.92, 0.18), (0.98, 0.13), (0.92, 0.09), (0.7, 0.05), (0.45, 0.045), (0.2, 0.06), (0.04, 0.09)]],
                     fins=[curve([(0.42, 0.24), (0.26, 0.29), (0.08, 0.25), (-0.08, 0.13), (0.06, 0.04), (0.24, 0.02), (0.4, 0.05)], n=6), curve([(0.78, 0.09), (0.7, 0.0), (0.58, -0.04), (0.66, 0.06)], n=6),
                           curve([(0.4, 0.07), (0.33, -0.01), (0.23, -0.05), (0.3, 0.06)], n=6)], eye=(0.89, 0.165, 0.012)),
    "cow": dict(body=[curve([(0.02, 0.6), (0.06, 0.65), (0.3, 0.63), (0.55, 0.64), (0.7, 0.67), (0.84, 0.71), (0.88, 0.63), (0.8, 0.5), (0.72, 0.36), (0.55, 0.29), (0.3, 0.29), (0.1, 0.33), (0.02, 0.45)], closed=True),
                      curve([(0.8, 0.7), (0.88, 0.74), (0.98, 0.62), (1.05, 0.54), (1.03, 0.48), (0.95, 0.49), (0.86, 0.57), (0.79, 0.6)], closed=True)], smooth=False,
                fins=[[(0.04, 0.45), (0.045, 0.22), (0.03, 0.0), (0.095, 0.0), (0.11, 0.2), (0.2, 0.34)], [(0.16, 0.36), (0.155, 0.2), (0.15, 0.0), (0.21, 0.0), (0.22, 0.2), (0.27, 0.34)],
                      [(0.6, 0.36), (0.61, 0.2), (0.6, 0.0), (0.66, 0.0), (0.68, 0.2), (0.71, 0.36)], [(0.7, 0.4), (0.72, 0.2), (0.715, 0.0), (0.775, 0.0), (0.78, 0.2), (0.8, 0.46)],
                      curve([(0.27, 0.32), (0.29, 0.22), (0.35, 0.21), (0.4, 0.31)], n=5), curve([(0.82, 0.71), (0.72, 0.72), (0.7, 0.68), (0.8, 0.66)], n=5),
                      curve([(0.86, 0.72), (0.88, 0.82), (0.95, 0.85), (0.915, 0.79), (0.92, 0.7)], n=5)], eye=(0.925, 0.635, 0.012),
                lines=[[(0.03, 0.62), (-0.03, 0.55), (-0.035, 0.3), (-0.03, 0.2)]]),
    "lizard": dict(body=[], tube=[[(-0.12, 0.03), (0.08, 0.03), (0.26, 0.055), (0.42, 0.085), (0.58, 0.1), (0.72, 0.12), (0.83, 0.16), (0.92, 0.17), (1.0, 0.155)], [0.008, 0.025, 0.05, 0.095, 0.105, 0.09, 0.065, 0.08, 0.035]],
                   fins=[], eye=(0.945, 0.182, 0.01), lines=[[(0.45, 0.08), (0.52, 0.055), (0.44, 0.01), (0.52, 0.0)], [(0.72, 0.1), (0.66, 0.05), (0.73, 0.01), (0.8, 0.0)]], thick=0.032),
    "crocodile": dict(body=[], tube=[[(-0.05, 0.03), (0.1, 0.05), (0.25, 0.08), (0.42, 0.105), (0.6, 0.11), (0.72, 0.11), (0.8, 0.12), (0.88, 0.105), (0.96, 0.095), (1.05, 0.092)], [0.012, 0.05, 0.085, 0.125, 0.13, 0.105, 0.105, 0.06, 0.045, 0.04]],
                      fins=[[(0.0 + 0.07 * k, 0.04 + 0.016 * k), (0.035 + 0.07 * k, 0.09 + 0.017 * k), (0.07 + 0.07 * k, 0.05 + 0.016 * k)] for k in range(6)] + [oval(0.805, 0.17, 0.025, 0.022)],
                      eye=(0.81, 0.172, 0.009), lines=[[(0.38, 0.08), (0.45, 0.055), (0.38, 0.01), (0.46, 0.005)], [(0.66, 0.08), (0.61, 0.05), (0.67, 0.01), (0.75, 0.005)]], thick=0.042,
                      strokes=[[(1.04, 0.088), (0.94, 0.088), (0.85, 0.095)]]),
}


def flat(c, name, x, y, s, color=GREY):
    """A grey outline of an animal, centred on x with its lowest part near y."""
    a = FLAT[name]
    q = lambda pts: [(x + (u - 0.5) * s, y + v * s) for u, v in np.asarray(pts, float)]  # noqa: E731
    for pts in a.get("lines", ()):
        c.spline(q(pts), color=color, width=max(0.7, a.get("thick", 0.018) * s * 72), cap="round")
    for pts in a["fins"]:
        c.polygon(q(pts), fill=color, color=color, width=0.2)
    if "tube" in a:
        mid, wide = a["tube"]
        p = curve(mid, n=8)
        c.polygon(q(sh.tube(p, np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(wide)), wide))), fill=color, color=color, width=0.2)
    for pts in a["body"]:
        c.polygon(q(pts if a.get("smooth") is False else curve(pts, closed=True)), fill=color, color=color, width=0.2)
    for pts in a.get("strokes", ()):
        c.path(q(pts), color="white", width=max(0.5, 0.9 * s))
    for p in a.get("dots", ()):
        c.circle(q([p])[0], 0.011 * s, fill="white", color=None, n=12)
    u, v, r = a["eye"]
    c.circle(q([(u, v)])[0], max(0.011, r * s), fill="white", color=None, n=16)


# ------------------------------------------------------------------------------------------------ parts
def row(c, x, y, wide, n=5, high=0.2, disc="accent", gap=0.28, arch=True, sag=0.0, width=0.7):
    """A row of n vertebrae with discs between them, from the side, centred on (x, y). sag bends the row upwards."""
    one = wide / (n + gap * (n - 1))
    for k in range(n):
        t = (k - (n - 1) / 2) / max(1, (n - 1) / 2)
        m = np.array([x + (k - (n - 1) / 2) * one * (1 + gap), y - sag * t * t])
        a = -math.degrees(math.atan(2 * sag * t / (wide / 2)))
        q = lambda pts: put(pts, *m, 1.0, a)  # noqa: E731, B023
        if arch:
            c.polygon(q([(-0.3 * one, 0.4 * high), (-0.36 * one, 1.7 * high), (0.0, 1.7 * high), (0.24 * one, 0.4 * high)]), fill=SKIN, color="ink", width=width)
        c.polygon(q(sh.blob(one / 2, high / 2, rough=0, n=40, power=4)), fill=SKIN, color="ink", width=width)
        if k < n - 1:
            c.polygon(q(sh.place(sh.blob(gap * one / 2 + 0.004, 0.46 * high, rough=0, n=32, power=3), (one * (1 + gap) / 2, -sag * 0.06), 0, 1.0, False)), fill=tint(disc, 0.35), color="ink", width=width * 0.8)


def pond_egg(c, x, y, a, b, embryo="ink", yolk="accent", width=0.9):
    """An egg in a cut with its embryo in the pond of the amnion, above the yolk; a and b are the half axes."""
    c.polygon(oval(x, y, a, b), fill="white", color="ink", width=1.8 * width)
    c.polygon(oval(x - 0.16 * a, y - 0.34 * b, 0.5 * a, 0.42 * b), fill=tint(yolk, 0.7), color="ink", width=width * 0.7)
    c.polygon(oval(x + 0.05 * a, y + 0.3 * b, 0.55 * a, 0.45 * b), fill=CLEAR, color="ink", width=width)
    c.spline([(x - 0.2 * a, y + 0.2 * b), (x + 0.0 * a, y + 0.48 * b), (x + 0.25 * a, y + 0.38 * b), (x + 0.18 * a, y + 0.22 * b)], color=embryo, width=4 * width, cap="round")


def limb_mark(c, x, y, s):
    """One, two, many: the plan of the limb, as a small sign with its shoulder at the top."""
    bone(c, (x, y), (x, y - 0.36 * s), 0.09 * s, ONE, width=0.5)
    for d in (-1, 1):
        bone(c, (x + 0.06 * d * s, y - 0.42 * s), (x + 0.08 * d * s, y - 0.7 * s), 0.065 * s, TWO, width=0.5)
    for k, (u, v) in enumerate([(-0.11, 0.78), (0.0, 0.77), (0.11, 0.78), (-0.15, 0.88), (-0.05, 0.88), (0.05, 0.88), (0.15, 0.88), (-0.18, 0.98), (-0.06, 0.98), (0.06, 0.98), (0.18, 0.98)]):
        c.polygon(oval(x + u * s, y - v * s, 0.045 * s, 0.042 * s, n=20), fill=fill_of(MANY), color="ink", width=0.4)
