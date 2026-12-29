"""Shared helpers for the figures of E4, Chapter 10, From fins to limbs. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. A limb is drawn in centimetres, with the shoulder (or the knee and elbow end)
at the origin, the free end down, and the front side, the side of the radius, at the left. One colour keeps one meaning:
ONE the single bone of the upper arm, TWO the two bones after it, MANY the small bones, DIGIT the digits. Fin rays are thin
grey lines. A restored part has a dashed line."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
LINE = 0.165                    # the distance of two lines of one label
GREY = tint("ink", 0.42)
SKIN = tint("membrane", 0.72)
PALE = tint("membrane", 0.86)
CLEAR = tint("water", 0.86)
MUD = tint("muted", 0.72)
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


def fill_of(color):
    return tint(color, 0.45) if str(color).startswith("series") else color


def frame(x, y, s, turn=0.0, flip=False):
    """The map from the centimetres of a limb to the page: the shoulder at (x, y), s inches for a centimetre."""
    a = math.radians(turn)
    m = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])

    def at(pts):
        q = np.array(pts, float).reshape(-1, 2) * (np.array([-1, 1]) if flip else 1)
        return q @ m.T * s + np.array([x, y])

    return at


def rod(p, q, a, b=0.0, waist=0.86):
    """The outline of a small bone from p to q, a wide at p and b wide at q, a little narrower between them."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / math.hypot(*(q - p))
    m = np.array([-d[1], d[0]])
    k = np.linspace(0, 1, 7)
    half = 0.5 * np.interp(k, [0, 1], [a, b or a]) * (1 - (1 - waist) * np.sin(np.pi * k))
    mid = p + (q - p) * k[:, None]
    return np.vstack([mid + m * half[:, None], (mid - m * half[:, None])[::-1]])


def round_off(pts, share=0.2, turns=2):
    """A closed outline with its corners cut round."""
    p = np.asarray(pts, float)
    for _ in range(turns):
        n = np.roll(p, -1, axis=0)
        p = np.stack([p + share * (n - p), n - share * (n - p)], axis=1).reshape(-1, 2)
    return p


def bone(c, at, outline, color, width=0.6, dash=False):
    """One bone. A dashed bone is restored: a light tint and a dashed line."""
    pts = at(round_off(outline))
    if dash:
        c.polygon(pts, fill=tint(color, 0.85), color=None)
        c.path(list(pts), color="ink", width=width, dash="dashed", closed=True)
    else:
        c.polygon(pts, fill=fill_of(color), color="ink", width=width)


def rays(c, at, inner, outer, n, width=0.35, color=GREY, bow=0.0):
    """n fin rays from the line `inner` to the line `outer`."""
    a, b = sh.resample(np.array(inner, float), n=n), sh.resample(curve(outer), n=n)
    for p, q in zip(a, b, strict=True):
        c.path(list(at([p, (p + q) / 2 + np.array([bow, 0]), q])) if bow else list(at([p, q])), color=color, width=width)


# ------------------------------------------------------------------------------------------------ three limbs, in centimetres
def eusthenopteron(c, at, width=0.6, n=44, ray=0.35, marks=False):
    """The front fin of Eusthenopteron, redrawn in outline after Andrews and Westoll as shown by Shubin and others (2006)."""
    inner = [(-0.95, -1.9), (-1.15, -2.9), (-0.8, -3.35), (-0.45, -3.9), (0.1, -4.6), (0.65, -4.95), (1.05, -4.8), (1.15, -4.2), (1.3, -3.7), (1.35, -3.1)]
    outer = [(-1.75, -2.6), (-2.25, -4.0), (-1.95, -5.3), (-1.0, -6.4), (0.35, -6.95), (1.6, -6.55), (2.45, -5.5), (2.65, -4.2), (2.35, -3.0)]
    c.polygon(at(np.vstack([curve(outer), np.array([(1.35, -2.8), (0.6, -2.2), (-0.6, -1.7)])])), fill=PALE, color=None)
    rays(c, at, inner, outer, n, ray)
    many = [
        [(0.55, -2.5), (0.2, -2.45), (0.3, -3.05), (0.95, -3.15), (1.3, -3.65), (1.32, -3.0), (0.95, -2.7)],
        [(0.1, -2.45), (-0.15, -2.45), (-0.45, -3.2), (-0.4, -3.75), (-0.1, -3.85), (0.12, -3.4), (0.2, -2.9)],
        [(0.4, -3.2), (0.9, -3.28), (0.98, -4.1), (0.62, -4.25), (0.36, -4.05)],
    ]
    for b in many:
        bone(c, at, b, MANY, width)
    for p, q, a in (((0.23, -3.5), (0.22, -4.6), 0.26), ((0.62, -4.35), (0.66, -4.95), 0.24), ((0.95, -4.2), (1.0, -4.8), 0.22)):
        bone(c, at, rod(p, q, a), MANY, width)
    bone(c, at, [(-0.02, -1.5), (-0.42, -1.55), (-0.78, -2.3), (-1.05, -2.95), (-0.88, -3.32), (-0.52, -3.28), (-0.28, -2.6), (-0.1, -2.0)], TWO, width)
    bone(c, at, [(0.52, -1.58), (0.08, -1.55), (0.02, -2.2), (0.5, -2.38), (0.6, -1.95)], TWO, width)
    bone(c, at, [(0.45, -0.02), (-0.48, -0.02), (-0.5, -0.6), (-0.36, -1.4), (0.5, -1.45), (0.5, -0.8)], ONE, width)


def tiktaalik(c, at, width=0.6, n=26, ray=0.35):
    """The front fin of Tiktaalik, redrawn in outline after Shubin and others (2006), Figures 2 and 4."""
    left = ([(-3.5, -8.0), (-3.35, -11.0), (-2.95, -13.5), (-1.7, -14.7), (-1.0, -16.6), (-0.4, -17.7)], [(-3.95, -11.0), (-3.75, -13.8), (-3.0, -16.4), (-1.9, -18.5), (-0.2, -20.0)])
    right = ([(2.6, -8.6), (2.95, -11.0), (3.5, -13.4), (3.3, -15.1), (2.4, -16.2), (1.7, -17.6)], [(3.6, -11.6), (3.95, -13.8), (3.4, -16.4), (2.2, -18.5), (0.35, -20.0)])
    web = np.vstack([np.array(left[0][:1]), curve(left[1]), curve(right[1])[::-1], np.array(right[0][:1])])
    c.polygon(at(web), fill=PALE, color=None)
    for a, b in (left, right):
        rays(c, at, a, b, n, ray)
    for b, dash in (
        ([(0.4, -10.95), (2.4, -10.9), (2.6, -11.7), (3.0, -13.1), (2.1, -13.6), (0.9, -13.5), (0.5, -12.6)], False),
        (rod((0.05, -10.4), (-0.6, -12.9), 0.7, 0.8), False), (rod((-0.85, -13.15), (-1.3, -14.3), 0.72, 0.8), False),
        (rod((0.35, -13.75), (-0.35, -15.1), 0.55, 0.65), True),
        ([(0.75, -13.8), (1.75, -13.8), (1.65, -14.7), (1.95, -15.6), (0.35, -15.65), (0.65, -14.7)], False),
        (rod((2.3, -13.85), (2.45, -15.5), 0.45, 0.5), True), (rod((3.05, -13.35), (3.25, -14.8), 0.4, 0.45), True),
        (rod((0.2, -15.9), (-0.35, -16.95), 0.5), True), (rod((0.88, -15.85), (0.9, -16.85), 0.8, 0.95, 0.92), False), (rod((1.7, -15.85), (1.9, -17.0), 0.5), False),
        (rod((0.3, -17.15), (0.1, -17.95), 0.45), True), (rod((1.05, -17.1), (1.15, -17.8), 0.8, 0.75, 0.95), True),
    ):
        bone(c, at, b, MANY, width, dash)
    bone(c, at, [(-2.6, -6.85), (-0.75, -7.5), (-0.65, -8.3), (-1.0, -10.2), (-1.7, -13.1), (-2.85, -13.2), (-3.2, -10.0), (-3.35, -7.6)], TWO, width)
    bone(c, at, [(0.15, -7.75), (2.05, -7.75), (2.1, -9.1), (2.4, -10.6), (0.65, -10.75), (0.1, -9.5)], TWO, width)
    bone(c, at, [(-1.7, -0.4), (-0.7, -0.02), (0.8, -0.02), (1.75, -0.4), (1.95, -2.0), (1.95, -3.3), (2.6, -4.9), (3.25, -6.2), (3.25, -7.25), (2.3, -7.6), (1.1, -7.1), (-0.5, -7.2), (-1.7, -6.6),
                 (-2.05, -5.0), (-2.1, -2.4)], ONE, width)


HAND = ((1.45, 0.34), (1.6, 0.36), (1.75, 0.38), (1.8, 0.38), (1.8, 0.36), (1.75, 0.34), (1.6, 0.3), (1.35, 0.2))
PARTS = (3, 3, 3, 3, 4, 4, 4, 3)


def finger(c, at, base, angle, long, wide, parts, width=0.5, color=DIGIT, first=1.25, last=0.62):
    """A digit: `parts` bones in a row from base, in the direction `angle` (0 is straight down, plus is to the right)."""
    a = math.radians(angle)
    d = np.array([math.sin(a), -math.cos(a)])
    share = np.array([first] + [1.0] * (parts - 2) + [0.8])
    ends = np.concatenate([[0], np.cumsum(share) / share.sum()]) * long
    p = np.array(base, float)
    for k in range(parts):
        u, v = wide * (1 - (1 - last) * k / parts), wide * (1 - (1 - last) * (k + 1) / parts)
        bone(c, at, rod(p + d * (ends[k] + 0.03 * long / 1.6), p + d * (ends[k + 1] - 0.03 * long / 1.6), u, v, 0.8), color, width)
    return p + d * long


def acanthostega(c, at, width=0.6, humerus=True):
    """The front limb of Acanthostega, redrawn in outline after Coates (1996). Gives the points past the tips of the digits."""
    centre = np.array([0.15, -3.75])
    tips = []
    for (long, wide), parts, ang in zip(HAND, PARTS, np.linspace(-64, 62, 8), strict=True):
        a = math.radians(ang)
        d = np.array([math.sin(a), -math.cos(a)])
        finger(c, at, centre + 2.45 * d, ang, long, wide, parts, width * 0.8)
        tips.append(centre + (2.45 + long) * d)
    for x, y, r in ((-0.95, -5.72, 0.2), (0.25, -5.85, 0.2), (0.95, -5.6, 0.22), (1.45, -5.1, 0.2)):
        bone(c, at, oval(x, y, r, r * 0.85, n=16), MANY, width * 0.8, dash=True)
    bone(c, at, rod((0.1, -4.75), (-0.2, -5.4), 0.5, 0.55), MANY, width)
    bone(c, at, [(-0.05, -3.5), (-0.55, -3.45), (-0.95, -4.3), (-1.15, -5.3), (-0.65, -5.5), (-0.25, -5.3), (-0.2, -4.4)], TWO, width)
    bone(c, at, [(1.3, -3.6), (0.45, -3.55), (0.4, -4.55), (0.75, -4.95), (1.3, -4.75), (1.45, -4.1)], TWO, width)
    if humerus:
        bone(c, at, [(-0.85, -0.05), (0.95, -0.05), (1.2, -0.9), (1.15, -1.6), (2.15, -2.0), (2.05, -3.4), (1.3, -3.25), (0.3, -3.4), (-0.35, -3.2), (-0.9, -2.3), (-1.0, -1.1)], ONE, width)
    return tips


def helix(c, x, y, long, high, turns=1.5, width=1.1):
    """A small double helix, lying, its middle at (x, y)."""
    t = np.linspace(0, turns * 2 * np.pi, 60)
    u = np.linspace(-long / 2, long / 2, 60)
    for k in range(3, 57, 5):
        c.path([(x + u[k], y + high / 2 * math.sin(t[k])), (x + u[k], y - high / 2 * math.sin(t[k]))], color=GREY, width=width * 0.5)
    for sgn, col in ((1, "series1"), (-1, "series2")):
        c.path(list(np.stack([x + u, y + sgn * high / 2 * np.sin(t)], axis=1)), color=col, width=width)


# ------------------------------------------------------------------------------------------------ whole animals (length 1, looking right)
def fish(c, x, y, s, width=0.8, fin=PALE, bones=False):
    """Eusthenopteron from the side. (x, y) is the middle of the root of the tail, s the length from the tail fin to the snout."""
    q = lambda pts: np.asarray(pts, float) * s + np.array([x, y])  # noqa: E731
    body = curve([(0.0, 0.035), (0.10, 0.062), (0.25, 0.088), (0.42, 0.1), (0.6, 0.097), (0.72, 0.075), (0.80, 0.035), (0.825, 0.0), (0.8, -0.025), (0.7, -0.06), (0.55, -0.09), (0.38, -0.095), (0.2, -0.075), (0.08, -0.05), (0.0, -0.035)], n=6)

    def lobe(root, tip, a, b, n=7):
        """A fin with a fleshy root: a fan from root to tip."""
        root, tip = np.array(root, float), np.array(tip, float)
        d = tip - root
        m = np.array([-d[1], d[0]])
        fan = curve([root + 0.13 * m, root + 0.45 * d + 0.75 * m * a, root + 0.8 * d + m * a, tip + 0.4 * m * a, tip - 0.35 * m * b, root + 0.78 * d - 0.95 * m * b, root + 0.42 * d - 0.7 * m * b, root - 0.13 * m], n=6)
        c.polygon(q(fan), fill=fin, color="ink", width=width * 0.8)
        for k in np.linspace(-0.8, 0.8, n):
            c.path(q([root + 0.4 * d + 0.35 * k * m * (a if k > 0 else b), root + (0.97 - 0.3 * abs(k)) * d + 0.85 * k * m * (a if k > 0 else b)]), color=GREY, width=width * 0.4)

    tail = curve([(0.05, 0.05), (-0.04, 0.1), (-0.105, 0.145), (-0.1, 0.07), (-0.1, 0.028), (-0.165, 0.0), (-0.1, -0.028), (-0.1, -0.07), (-0.105, -0.145), (-0.04, -0.1), (0.05, -0.05)], n=6)
    c.polygon(q(tail), fill=fin, color="ink", width=width * 0.8)
    for v in np.linspace(-0.125, 0.125, 11):
        c.path(q([(0.0, v * 0.35), (-0.088 if abs(v) > 0.02 else -0.14, v)]), color=GREY, width=width * 0.4)
    for root, tip, a, b in (((0.14, 0.055), (0.06, 0.155), 0.32, 0.42), ((0.3, 0.085), (0.21, 0.175), 0.3, 0.4), ((0.16, -0.055), (0.08, -0.155), 0.42, 0.32), ((0.31, -0.08), (0.22, -0.165), 0.42, 0.3)):
        lobe(root, tip, a, b)
    c.polygon(q(body), fill=SKIN, color=None)
    c.path(q(body), color="ink", width=width)
    lobe((0.585, -0.055), (0.44, -0.15), 0.36, 0.36)
    c.spline(q([(0.63, 0.095), (0.6, 0.04), (0.605, -0.04), (0.63, -0.075)]), color="ink", width=width * 0.7)
    c.spline(q([(0.81, -0.012), (0.76, -0.022), (0.70, -0.018)]), color="ink", width=width * 0.7)
    c.circle(q([(0.755, 0.028)])[0], 0.011 * s, fill="ink", color=None, n=20)


def paddle(p, q, r, wide, ends, palm, digits, long, fat, spread, turn=0.0):
    """A limb in its skin: the arm from p over the elbow q to the wrist r, a palm and the digits; one outline."""
    p, q, r = (np.array(v, float) for v in (p, q, r))
    a = math.degrees(math.atan2(*(r - q)[::-1])) + turn
    d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
    parts = [sh.tube(curve([p, q, r], n=10), np.linspace(wide, wide * ends, len(curve([p, q, r], n=10)))), oval(*(r + 0.55 * palm * d), palm, 0.85 * palm, turn=a)]
    tips = []
    for k, b in enumerate(np.linspace(-spread, spread, digits)):
        e = np.array([math.cos(math.radians(a + b)), math.sin(math.radians(a + b))])
        n = long * (1 - 0.22 * abs(b / spread) ** 2) * (0.85 if k == 0 else 1)
        s = r + 0.4 * palm * d + 0.6 * palm * e
        parts.append(sh.tube(np.array([s, s + (n + 0.2 * palm) * e]), np.array([fat, fat * 0.72])))
        tips.append(s + (n + 0.2 * palm) * e)
    return sh.union(parts, grain=0.006), tips


def acantho_body(c, x, y, s, width=1.0, back=None):
    """Acanthostega from the side, looking right. (x, y) is the middle of the body behind the head at height 0, s the length."""
    q = lambda pts: np.asarray(pts, float) * s + np.array([x, y])  # noqa: E731
    fin = curve([(0.36, 0.045), (0.24, 0.085), (0.12, 0.092), (0.03, 0.06), (-0.015, 0.0), (0.03, -0.05), (0.12, -0.075), (0.24, -0.075), (0.34, -0.05)], n=8)
    c.polygon(q(fin), fill=PALE, color="ink", width=width * 0.8)
    for k in np.linspace(0.04, 0.33, 22):
        up = np.interp(k, [0.03, 0.12, 0.24, 0.36], [0.055, 0.086, 0.08, 0.045])
        dn = np.interp(k, [0.03, 0.12, 0.24, 0.34], [0.046, 0.07, 0.07, 0.05])
        mid = 0.02 * (k - 0.02) / 0.3
        c.path(q([(k + 0.03, mid + 0.012), (k, up)]), color=GREY, width=width * 0.4)
        c.path(q([(k + 0.03, -mid - 0.01), (k, -dn)]), color=GREY, width=width * 0.4)
    if back is not None:
        c.polygon(paddle(*q(back[:3]), *back[3])[0], fill=tint("membrane", 0.6), color="ink", width=width * 0.8)
    body = curve([(0.02, 0.0), (0.12, 0.015), (0.25, 0.03), (0.36, 0.052), (0.5, 0.07), (0.65, 0.072), (0.78, 0.064), (0.84, 0.062), (0.885, 0.07), (0.92, 0.062), (0.96, 0.04), (1.0, 0.008), (0.995, -0.01),
                  (0.95, -0.027), (0.86, -0.04), (0.78, -0.052), (0.65, -0.07), (0.5, -0.07), (0.38, -0.055), (0.25, -0.025), (0.12, -0.012)], n=8, closed=True)
    c.polygon(q(body), fill=SKIN, color="ink", width=width)
    c.spline(q([(0.996, 0.0), (0.95, -0.006), (0.89, -0.004), (0.86, 0.002)]), color="ink", width=width * 0.7)
    c.spline(q([(0.815, 0.056), (0.8, 0.02), (0.808, -0.03)]), color="ink", width=width * 0.7)
    c.circle(q([(0.893, 0.055)])[0], 0.0095 * s, fill="ink", color=None, n=20)
    return q


def flat_head(c, at, width=0.9, jaw=True):
    """The head and chest of a flat-headed fish from the side, looking right, the shoulder at the origin; units are inches."""
    out = curve([(-0.62, 0.3), (-0.3, 0.33), (0.0, 0.335), (0.3, 0.31), (0.44, 0.33), (0.52, 0.29), (0.75, 0.17), (0.88, 0.06), (0.8, -0.03), (0.5, -0.1), (0.1, -0.13), (-0.3, -0.14), (-0.62, -0.13)], n=8)
    c.polygon(at(out), fill=SKIN, color=None)
    c.path(list(at(out)), color="ink", width=width)
    c.circle(at([(0.45, 0.275)])[0], 0.026, fill="ink", color=None, n=20)
    c.spline(at([(0.87, 0.04), (0.65, 0.02), (0.42, 0.03)]), color="ink", width=width * 0.7)
    c.spline(at([(0.2, 0.32), (0.15, 0.12), (0.2, -0.1)]), color="ink", width=width * 0.7)
