"""Shared helpers for the figures of E4, Chapter 11, Coal forests, eggs and our own line. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. What was found in the rock is drawn with a full line and a full tint, what is
restored with a light tint or a dashed line. The shapes rest on published measurements, which each program names. Animals face left."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label
SKIN = tint("membrane", 0.72)
PALE = tint("membrane", 0.86)
BONE = tint("muted", 0.86)
CLEAR = tint("water", 0.86)
DARKWATER = tint("water", 0.55)
MUD = tint("muted", 0.72)
SAND = tint("wall", 0.72)
PEAT = tint("membrane", 0.35)
COAL = tint("ink", 0.12)
BARK = tint("membrane", 0.45)
LEAF = tint("plastid", 0.35)
FERN = tint("plastid", 0.2)
# one colour is one bone in every figure of the chapter
ARTICULAR, QUADRATE, STAPES, ANGULAR = tint("series1", 0.3), tint("series2", 0.25), tint("series4", 0.3), tint("series3", 0.35)
HOLE = tint("accent", 0.35)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    """Points of a unit drawing moved to (x, y) on the page."""
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def scale_bar(c, x, y, long, words, above=True):
    c.segment((x, y), (x + long, y), color="ink", width=1.4)
    for u in (x, x + long):
        c.segment((u, y - 0.03), (u, y + 0.03), color="ink", width=0.8)
    say(c, x + long / 2, y + (0.1 if above else -0.11), words)


# ------------------------------------------------------------------------------------------------ plants of the swamp
def tuft(c, x, y, long, wide, n=17, width=0.7, color=LEAF, droop=0.35):
    """Long narrow leaves that spread from the top of a pole at (x, y) and droop."""
    for k in np.linspace(-1, 1, n):
        a = math.radians(90 - 105 * k)
        p = np.array([math.cos(a) * wide, math.sin(a) * long])
        c.spline([(x, y - 0.25 * long * abs(k)), (x + 0.55 * p[0], y + 0.75 * p[1] + 0.1 * long * (1 - abs(k))), (x + p[0], y + p[1] - droop * long * abs(k))], color=color, width=width, cap="round")


def crown(x, y, angle, long, wide, depth):
    """A crown that forks in two again and again: the tubes of its branches and the lines of its last twigs."""
    a = math.radians(angle)
    p, q = np.array([x, y], float), np.array([x + long * math.cos(a), y + long * math.sin(a)])
    tubes, twigs = [sh.tube(np.array([p, q]), np.array([wide, wide * 0.78]))], []
    if depth == 0:
        return tubes, [(p, q)]
    for s in (-1, 1):
        t, g = crown(*q, angle + s * (22 + 3 * depth), long * 0.76, wide * 0.7, depth - 1)
        tubes, twigs = tubes + t, twigs + g
    return tubes, twigs


def club_moss(c, x, y, tall, wide, share=0.8, lean=0.0, depth=3, width=0.8, marks=True, leaf=0.1, grain=0.008):
    """A grown giant club moss with its foot at (x, y): `tall` is its height, `share` the part of it below the first fork."""
    top = np.array([x + lean, y + share * tall])
    k = np.linspace(0, 1, 24)
    mid = np.stack([x + lean * k ** 1.5, y + share * tall * k], axis=1)
    half = wide * np.interp(k, [0, 0.03, 0.08, 1], [1.0, 0.72, 0.56, 0.36])
    left, right = mid - np.stack([half, 0 * half], axis=1), mid + np.stack([half, 0 * half], axis=1)
    rest = tall * (1 - share)
    parts, arms, twigs = [np.concatenate([left, right[::-1]])], [], []
    for s in (-1, 1):
        t, g = crown(*(top - (0, 0.02 * tall ** 0.5)), 90 + s * 27, rest * 0.42, wide * 0.62, depth)
        arms, twigs = arms + t, twigs + g
    # the shallow arms that carried the rootlets
    for s in (-1, 1):
        parts.append(curve([(x - 0.2 * s * wide, y + 0.5 * wide), (x + 0.75 * s * wide, y + 0.55 * wide), (x + 1.7 * s * wide, y + 0.18 * wide), (x + 2.9 * s * wide, y - 0.1 * wide), (x + 1.5 * s * wide, y - 0.25 * wide), (x - 0.2 * s * wide, y - 0.25 * wide)], n=6, closed=True))
    for p, q in twigs:
        for t in np.linspace(0.1, 1.0, 5):
            m = p + t * (q - p)
            for s in (-1, 1):
                c.spline([m, m + leaf * np.array([0.55 * s, 0.12]), m + leaf * np.array([0.95 * s, -0.45])], color=LEAF, width=0.55, cap="round")
    foot = sh.union(parts, grain=grain)
    for one in [*arms, foot]:           # first all the edges, then all the fills: one outline round trunk and crown
        c.polygon(one, fill=BARK, color="ink", width=2 * width)
    for one in [*arms, foot]:
        c.polygon(one, fill=BARK, color=None)
    if marks:
        for j in range(3, 22, 1):
            m, h = mid[j], half[j]
            for s in (-0.5, 0.0, 0.5):
                c.segment(m + (s * h * 1.1, 0.0 + 0.03 * (s == 0)), m + (s * h * 1.1, 0.018 + 0.03 * (s == 0)), color="ink", width=0.4)
    return top


def young_pole(c, x, y, tall, wide, tuft_long=0.0, width=0.8):
    t = tuft_long or 0.22 * tall
    c.polygon([(x - wide * 0.65, y), (x - wide * 0.42, y + 0.06), (x - wide * 0.33, y + tall - t), (x + wide * 0.33, y + tall - t), (x + wide * 0.42, y + 0.06), (x + wide * 0.65, y)], fill=BARK, color="ink", width=width)
    for lift in (0.0, 0.3, 0.6):
        tuft(c, x, y + tall - t * (1.0 - lift * 0.6), t * (0.75 - 0.2 * lift), t * (0.75 - 0.35 * lift), n=11, width=0.6)


def frond_leaf(c, p, angle, long, width=0.7):
    """A fern leaf that arches from p; angle is its first direction in degrees."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    out = np.array([math.copysign(1, d[0]) if abs(d[0]) > 0.05 else 0, 0])
    q1, q2 = np.array(p) + 0.45 * long * d + (0, 0.1 * long), np.array(p) + 0.8 * long * d * (1, 0.6) + 0.1 * long * out
    q3 = q2 + np.array([0.22 * long * out[0], -0.25 * long])
    mid = curve([p, q1, q2, q3], n=8)
    c.path(mid, color=FERN, width=width)
    t = sh.tangents(mid)
    for k in range(3, len(mid), 2):
        nrm = np.array([-t[k][1], t[k][0]])
        size = 0.2 * long * math.sin(math.pi * min(0.95, 0.15 + 0.8 * k / len(mid)))
        for s in (-1, 1):
            c.path([mid[k], mid[k] + s * size * nrm + 0.3 * size * t[k]], color=LEAF, width=width * 0.8)


def tree_fern(c, x, y, tall, wide, leaf=0.42, width=0.8, n=9):
    top = (x, y + tall - 0.35 * leaf)
    c.polygon([(x - wide * 0.8, y), (x - wide * 0.45, y + 0.1), (x - wide * 0.35, top[1]), (x + wide * 0.35, top[1]), (x + wide * 0.45, y + 0.1), (x + wide * 0.8, y)], fill=tint("membrane", 0.3), color="ink", width=width)
    for a in np.linspace(8, 172, n):
        frond_leaf(c, top, a, leaf)


def horsetail(c, x, y, tall, wide=0.03, width=0.6, whorls=9):
    c.polygon([(x - wide / 2, y), (x - wide * 0.15, y + tall), (x + wide * 0.15, y + tall), (x + wide / 2, y)], fill=tint("plastid", 0.5), color="ink", width=width * 0.8)
    for k in np.linspace(0.3, 0.97, whorls):
        r = 0.16 * tall * (1.05 - 0.75 * k)
        m = (x, y + k * tall)
        for s in (-1, 1):
            for up in (0.25, 0.6):
                c.spline([m, (x + 0.6 * s * r, m[1] + 0.5 * up * r), (x + s * r, m[1] + up * r)], color=LEAF, width=width)


# ------------------------------------------------------------------------------------------------ insects from above, 1 = the span
def dragon(c, x, y, span, width=0.8, body=1.0, turn=0.0, vein=0.35):
    """A dragonfly or griffinfly from above, head up. (x, y) is the middle of the chest, span from tip to tip."""
    q = lambda pts: put(pts, x, y, span, turn)  # noqa: E731
    fore = curve([(0.02, 0.035), (0.12, 0.075), (0.3, 0.1), (0.46, 0.105), (0.5, 0.085), (0.47, 0.055), (0.33, 0.028), (0.15, 0.008), (0.02, 0.012)], closed=True)
    hind = curve([(0.02, 0.0), (0.13, 0.008), (0.3, -0.012), (0.43, -0.035), (0.455, -0.062), (0.41, -0.09), (0.26, -0.1), (0.1, -0.09), (0.03, -0.045)], closed=True)
    flip = np.array([-1, 1])
    for wing in (hind, fore):
        for m in (np.array([1, 1]), flip):
            c.polygon(q(wing * m), fill=CLEAR, color="ink", width=width * 0.8)
    for m in (np.array([1, 1]), flip):
        for line in ([(0.03, 0.03), (0.2, 0.076), (0.47, 0.092)], [(0.03, 0.026), (0.2, 0.056), (0.46, 0.075)], [(0.03, 0.022), (0.2, 0.036), (0.42, 0.055)],
                     [(0.04, -0.008), (0.2, -0.014), (0.43, -0.052)], [(0.04, -0.018), (0.2, -0.04), (0.42, -0.07)], [(0.04, -0.03), (0.18, -0.066), (0.33, -0.09)]):
            c.spline(q(np.array(line) * m), color="ink", width=vein)
        for u in (0.12, 0.18, 0.24, 0.3, 0.36, 0.42):
            c.path(q(np.array([(u, 0.04 + 0.11 * u), (u + 0.006, 0.066 + 0.075 * u)]) * m), color="ink", width=vein * 0.8)
            c.path(q(np.array([(u, -0.004 - 0.09 * u), (u + 0.004, -0.045 - 0.075 * u)]) * m), color="ink", width=vein * 0.8)
    tail = curve([(0, -0.02), (0, -0.2), (0, -0.4)], n=10)
    c.polygon(q(sh.tube(tail, body * np.interp(np.linspace(0, 1, len(tail)), [0, 0.15, 0.4, 0.9, 1], [0.035, 0.032, 0.022, 0.026, 0.014]))), fill=SKIN, color="ink", width=width)
    for v in np.linspace(-0.08, -0.36, 7):
        c.path(q([(-0.011 * body, v), (0.011 * body, v)]), color="ink", width=vein)
    c.polygon(q(oval(0, 0.012, 0.03 * body, 0.045)), fill=SKIN, color="ink", width=width)
    for s in (-1, 1):
        c.polygon(q(oval(0.018 * s * body, 0.072, 0.019 * body, 0.019)), fill=tint("ink", 0.4), color="ink", width=width * 0.7)


# ------------------------------------------------------------------------------------------------ the egg
def egg(c, x, y, a, b, shell=True, width=0.9):
    """An egg with four skins in a cut: a thick line for the shell, the amnion with the embryo, the yolk and the bag for waste."""
    c.polygon(oval(x, y, a, b), fill="white", color="ink", width=2.0 * width if shell else width)
    c.polygon(oval(x, y, 0.9 * a, 0.88 * b), fill=PALE, color="ink", width=width * 0.5)
    c.polygon(oval(x + 0.3 * a, y - 0.3 * b, 0.42 * a, 0.42 * b), fill=tint("rna", 0.55), color="ink", width=width * 0.7)
    c.polygon(oval(x + 0.52 * a, y + 0.26 * b, 0.25 * a, 0.28 * b), fill=tint("signal", 0.75), color="ink", width=width * 0.7)
    c.polygon(oval(x - 0.28 * a, y + 0.08 * b, 0.48 * a, 0.58 * b), fill=CLEAR, color="ink", width=width)
    embryo(c, x - 0.28 * a, y + 0.1 * b, 0.62 * min(a, b))


def embryo(c, x, y, s, width=0.7):
    """A small curled embryo, drawn as a sketch: a large head with an eye, a curved back and buds of limbs."""
    back = curve([(-0.28, 0.32), (0.05, 0.5), (0.4, 0.3), (0.5, -0.1), (0.3, -0.45), (-0.05, -0.5), (-0.25, -0.35)], n=8)
    wide = np.interp(np.linspace(0, 1, len(back)), [0, 0.2, 0.6, 1], [0.34, 0.3, 0.26, 0.05])
    body = sh.union([sh.tube(back, wide), oval(-0.27, 0.22, 0.26, 0.23, turn=30), oval(0.16, 0.05, 0.13, 0.07, turn=200), oval(0.08, -0.25, 0.12, 0.06, turn=160)], grain=0.02)
    c.polygon(put(body, x, y, s), fill=SKIN, color="ink", width=width)
    c.circle(put([(-0.32, 0.24)], x, y, s)[0], 0.06 * s, fill="ink", color=None, n=16)


# ------------------------------------------------------------------------------------------------ a hand, 1 = 18.5 cm
def hand(c, x, y, s, turn=0.0, flip=False, width=0.9):
    """The back of an open hand with a piece of the wrist. (x, y) is the middle of the wrist, s the length of the hand."""
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    palm = curve([(-0.15, -0.12), (-0.155, 0.02), (-0.2, 0.2), (-0.215, 0.4), (-0.19, 0.5), (-0.06, 0.535), (0.08, 0.525), (0.19, 0.47), (0.21, 0.36), (0.19, 0.2), (0.15, 0.03), (0.14, -0.12)], closed=True)
    fingers = [
        ([(-0.155, 0.42), (-0.19, 0.62), (-0.215, 0.85)], 0.088),       # the index finger, on the side of the thumb
        ([(-0.05, 0.44), (-0.06, 0.7), (-0.062, 0.955)], 0.092),
        ([(0.055, 0.44), (0.075, 0.66), (0.088, 0.895)], 0.088),
        ([(0.15, 0.4), (0.19, 0.58), (0.222, 0.755)], 0.076),
    ]
    parts = [palm]
    for line, wide in fingers:
        p = curve(line, n=10)
        k = np.linspace(0, 1, len(p))
        t = wide * np.interp(k, [0, 0.4, 0.62, 0.9, 1], [1.12, 1.0, 1.04, 0.86, 0.8])
        parts.append(sh.tube(p, t))
        parts.append(oval(*p[-1], 0.4 * wide, 0.46 * wide))
    p = curve([(-0.12, 0.12), (-0.24, 0.27), (-0.33, 0.41), (-0.375, 0.54)], n=10)
    parts.append(sh.tube(p, np.interp(np.linspace(0, 1, len(p)), [0, 0.45, 0.85, 1], [0.16, 0.115, 0.095, 0.08])))
    parts.append(oval(*p[-1], 0.041, 0.045))
    c.polygon(q(sh.union(parts, grain=0.006)), fill=tint("membrane", 0.9), color="ink", width=width)
    # nails and creases
    for (line, wide), a in zip(fingers, (6, 1, -4, -10), strict=True):
        u, v = line[-1]
        c.polygon(q(oval(u, v + 0.003, 0.27 * wide, 0.36 * wide, turn=a)), fill="white", color="ink", width=0.5)
        m = np.array(line[1])
        c.path(q([m + (-0.24 * wide, 0.0), m + (0.24 * wide, 0.004)]), color="ink", width=0.5)
    c.polygon(q(oval(-0.376, 0.542, 0.024, 0.032, turn=16)), fill="white", color="ink", width=0.5)
    c.path(q([(-0.29, 0.36), (-0.265, 0.385)]), color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ skulls from the side, 1 = the length of the skull
SKULLS = {     # outline, eye socket (x, y, half width, half height), openings, the longest tooth
    "closed": ([(0, 0.15), (0.02, 0.26), (0.15, 0.37), (0.35, 0.45), (0.6, 0.5), (0.85, 0.49), (0.98, 0.41), (1.0, 0.25), (0.96, 0.09), (0.86, 0.07), (0.7, 0.12), (0.45, 0.115), (0.2, 0.1), (0.03, 0.09)],
               (0.47, 0.31, 0.085, 0.08), [], None),
    "one": ([(0, 0.16), (0.02, 0.3), (0.18, 0.42), (0.42, 0.5), (0.62, 0.55), (0.8, 0.51), (0.95, 0.39), (1.0, 0.2), (0.97, 0.07), (0.9, 0.05), (0.72, 0.1), (0.5, 0.12), (0.3, 0.09), (0.2, 0.125), (0.03, 0.1)],
            (0.62, 0.39, 0.075, 0.075), [(0.82, 0.25, 0.075, 0.095)], 0.29),
    "two": ([(0, 0.13), (0.015, 0.24), (0.1, 0.36), (0.28, 0.45), (0.5, 0.49), (0.8, 0.5), (0.97, 0.45), (1.0, 0.27), (0.95, 0.08), (0.86, 0.06), (0.7, 0.09), (0.45, 0.11), (0.2, 0.1), (0.03, 0.06)],
            (0.36, 0.31, 0.1, 0.09), [(0.7, 0.395, 0.13, 0.05), (0.71, 0.21, 0.135, 0.07)], None),
}


def skull(c, x, y, s, kind, width=0.8):
    """A skull with its lower jaw, facing left. (x, y) is the point under the tip of the snout at the height of the jaw joint."""
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    outline, eye, holes, long = SKULLS[kind]
    for u in np.linspace(0.055, 0.6, 11):
        big = long is not None and abs(u - long) < 0.03
        half, t = (0.02, 0.15) if big else (0.014, 0.085)
        c.polygon(q([(u - half, 0.125), (u + half, 0.125), (u + 0.006, 0.125 - t)]), fill="white", color="ink", width=width * 0.6)
    jaw = curve([(0.03, 0.02), (0.06, 0.04), (0.3, 0.035), (0.55, 0.045), (0.72, 0.085), (0.84, 0.055), (0.93, 0.055), (0.985, 0.03), (0.96, -0.02), (0.82, -0.07), (0.55, -0.075), (0.25, -0.055), (0.06, -0.035)], closed=True)
    c.polygon(q(jaw), fill=BONE, color="ink", width=width)
    c.polygon(q(curve(outline, closed=True)), fill=BONE, color="ink", width=width)
    c.polygon(q(oval(*eye)), fill="white", color="ink", width=width)
    c.polygon(q(oval(0.075, 0.23 if kind != "one" else 0.27, 0.025, 0.02)), fill=tint("ink", 0.5), color="ink", width=width * 0.5)
    for h in holes:
        c.polygon(q(oval(*h)), fill=HOLE, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ Dimetrodon, 1 = one metre
def dimetrodon(c, x, y, s, long=4.6, tail=0.5, sail=1.35, width=0.9, spines=26, skin=0.86):
    """The animal from the side, head to the left, feet at the height y, tip of the snout at x. `tail` is its part of the length."""
    L = long
    trunk = L * (1 - tail)              # from the snout to the hip
    g = trunk / 2.3
    hip, neck = trunk, 0.62 * g
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    back = lambda u: g * np.interp(u / g, [0.55, 0.8, 1.4, 2.0, 2.3], [0.62, 0.66, 0.7, 0.67, 0.62])  # noqa: E731
    if not tail:                        # a tail that was not counted: dashed
        c.path(q(curve([(hip, 0.58 * g), (hip + 0.45 * g, 0.34 * g), (hip + 1.05 * g, 0.12 * g), (hip + 0.5 * g, 0.22 * g), (hip, 0.3 * g)], n=6)), color="muted", width=width, dash="dashed")
    # the far legs
    for u, d in ((0.86 * g, -0.1), (2.12 * g, 0.12)):
        leg(c, q, u, g, d, tint("membrane", 0.6), width)
    # the sail: pale skin with a dashed upper edge, the spines free above it
    u = np.linspace(neck + 0.06 * g, hip + 0.02 * g, spines)
    k = (u - u[0]) / (u[-1] - u[0])
    rise = sail * np.sin(np.pi * (0.06 + 0.88 * k) ** 0.92) ** 0.72
    lean = 0.16 * g * (k - 0.42)
    foot = np.stack([u, back(u) - 0.03 * g], axis=1)
    tips = np.stack([u + lean, back(u) + rise], axis=1)
    edge = foot + skin * (tips - foot)
    c.polygon(q(np.concatenate([foot, curve(edge, n=4)[::-1]])), fill=tint("accent", 0.8), color=None)
    c.path(q(curve(edge, n=4)), color="muted", width=width * 0.8, dash="dashed")
    for a, b in zip(foot, tips, strict=True):
        m = (a + b) / 2 + np.array([-0.012 * g, 0])
        c.spline(q([a, m, b]), color="ink", width=width * 0.85)
    # body and tail in one outline
    top = [(0.55 * g, 0.63 * g), (0.8 * g, 0.66 * g), (1.4 * g, 0.7 * g), (2.0 * g, 0.67 * g), (hip, 0.61 * g)]
    if tail:
        end = [(hip + 0.35 * (L - hip), 0.42 * g), (hip + 0.7 * (L - hip), 0.2 * g), (L, 0.06 * g), (hip + 0.7 * (L - hip), 0.12 * g), (hip + 0.35 * (L - hip), 0.24 * g)]
    else:
        end = [(hip + 0.1 * g, 0.5 * g), (hip + 0.08 * g, 0.4 * g)]
    low = [(hip - 0.1 * g, 0.24 * g), (1.6 * g, 0.18 * g), (1.1 * g, 0.2 * g), (0.75 * g, 0.28 * g), (0.55 * g, 0.36 * g)]
    c.polygon(q(curve([*top, *end, *low], closed=True)), fill=SKIN, color="ink", width=width)
    # head: a high skull, a mouth line, an eye far back
    head = curve([(0.0, 0.43 * g), (0.015 * g, 0.52 * g), (0.12 * g, 0.6 * g), (0.3 * g, 0.67 * g), (0.45 * g, 0.7 * g), (0.58 * g, 0.66 * g), (0.64 * g, 0.55 * g), (0.6 * g, 0.4 * g), (0.45 * g, 0.34 * g), (0.2 * g, 0.35 * g), (0.04 * g, 0.37 * g)], closed=True)
    c.polygon(q(head), fill=SKIN, color="ink", width=width)
    c.spline(q([(0.005 * g, 0.42 * g), (0.15 * g, 0.43 * g), (0.28 * g, 0.4 * g), (0.5 * g, 0.43 * g)]), color="ink", width=width * 0.8)
    for v, t in ((0.06, 0.03), (0.17, 0.055), (0.24, 0.028), (0.31, 0.024), (0.38, 0.02)):
        r = np.interp(v, [0, 0.15, 0.28, 0.5], [0.42, 0.43, 0.4, 0.43]) * g
        c.polygon(q([(v * g - 0.01 * g, r), (v * g + 0.01 * g, r), (v * g, r - t * g)]), fill="white", color="ink", width=width * 0.45)
    c.circle(q([(0.43 * g, 0.59 * g)])[0], 0.022 * g * s, fill="ink", color=None, n=16)
    c.circle(q([(0.045 * g, 0.52 * g)])[0], 0.009 * g * s, fill="ink", color=None, n=10)
    for u, d in ((0.78 * g, 0.12), (2.05 * g, -0.12)):
        leg(c, q, u, g, d, SKIN, width)


def leg(c, q, u, g, d, fill, width):
    """A leg that stands out to the side: thick upper part, bent joint, broad foot with claws, seen from the side."""
    arm = [(u, 0.4 * g), (u + 0.9 * d * g, 0.29 * g), (u + 0.35 * d * g, 0.13 * g), (u + 0.1 * d * g, 0.04 * g)]
    limb = sh.tube(curve(arm, n=6), g * np.interp(np.linspace(0, 1, 19), [0, 0.4, 0.75, 1], [0.2, 0.14, 0.09, 0.08]))
    p = (u + 0.1 * d * g, 0.03 * g)
    foot = sh.tube(np.array([(p[0] + 0.03 * g, p[1] + 0.01 * g), (p[0] - 0.06 * g, p[1]), (p[0] - 0.15 * g, p[1] - 0.012 * g)]), g * np.array([0.07, 0.06, 0.03]))
    c.polygon(q(sh.union([limb, foot], grain=0.012 * g)), fill=fill, color="ink", width=width)
    for k in (0.0, 0.03, 0.06):
        c.segment(*q([(p[0] - 0.15 * g + k * g, p[1] - 0.012 * g + 0.25 * k * g), (p[0] - 0.18 * g + k * g, p[1] - 0.03 * g)]), color="ink", width=width * 0.7)


# ------------------------------------------------------------------------------------------------ the track with five clawed toes, 1 = the length of the print
def footprint(c, x, y, s, turn=0.0, width=0.8):
    q = lambda pts: put(pts, x, y, s, turn)  # noqa: E731
    parts = [oval(0, 0.13, 0.2, 0.15)]
    toes = [(-0.17, 0.12, -0.36, 0.3), (-0.12, 0.2, -0.27, 0.55), (-0.02, 0.22, -0.08, 0.76), (0.08, 0.2, 0.14, 0.8), (0.16, 0.12, 0.35, 0.42)]
    for a, b, u, v in toes:
        parts += [sh.tube(np.array([(a, b), ((a + u) / 2 - 0.01, (b + v) / 2), (u, v)]), np.array([0.13, 0.1, 0.085])), oval(u, v, 0.05, 0.055)]
    c.polygon(q(sh.union(parts, grain=0.012)), fill=tint("ink", 0.62), color="ink", width=width)
    for a, b, u, v in toes:
        d = np.array([u - a, v - b])
        d = d / np.hypot(*d)
        n = np.array([-d[1], d[0]])
        e = np.array([u, v]) + 0.05 * d
        c.polygon(q([e + 0.028 * n, e - 0.028 * n, e + 0.1 * d]), fill="ink", color="ink", width=0.3)
