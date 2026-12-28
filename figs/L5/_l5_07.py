"""Helpers shared by the figures of L5, Chapter 7, "Birds".

A bird is drawn from the side, head at the right, from a few numbers: a line through its body with widths, a head, a
bill, a tail and legs. Each bird is scaled so that the distance from the tip of its bill to the tip of its tail, along
the body, is 1. Field guides measure length in this way, so `put(x, y, s)` with s in the units of the drawing gives
birds at one scale. The proportions were set by eye from the descriptions of the sources of the chapter; no photograph
was traced."""

from dataclasses import dataclass, field

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.60)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
RED = tint("accent", 0.25)
WOOD = "membrane"
GREEN = "plastid"
SKY = "water"
LINE = 0.165


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y (canvas in inches)."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), r"\strut " + one, **kw)


def oval(x, y, a, b=0.0, n=40, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


@dataclass
class Bird:
    spine: list            # (x, y, width) from the root of the tail to the neck
    head: tuple            # (x, y, radius)
    bill: tuple            # (length, depth, angle in degrees, droop of the tip)
    tail: tuple            # (length, width at the root, width at the tip, angle in degrees)
    legs: tuple            # (x of the hip, length under the body, lean)
    crest: list = field(default_factory=list)
    foot: float = 0.07


BIRDS = {
    "sparrow": Bird([(-0.24, -0.05, .12), (-0.10, 0.0, .26), (0.06, 0.08, .34), (0.19, 0.19, .30), (0.26, 0.28, .23)],
                    (0.275, 0.305, .125), (.085, .085, -6, .1), (.27, .085, .10, 205), (0.03, .10, 0.02)),
    "tit": Bird([(-0.20, -0.05, .12), (-0.08, 0.0, .26), (0.06, 0.08, .32), (0.18, 0.17, .30), (0.25, 0.25, .25)],
                (0.265, 0.275, .125), (.07, .055, -4, .1), (.36, .075, .085, 205), (0.05, .11, 0.02)),
    "robin": Bird([(-0.18, -0.03, .12), (-0.06, 0.04, .30), (0.07, 0.13, .39), (0.18, 0.25, .33), (0.23, 0.33, .27)],
                  (0.245, 0.355, .135), (.09, .036, 0, .1), (.34, .08, .09, 207), (0.05, .17, 0.02)),
    "wren": Bird([(-0.20, 0.04, .14), (-0.09, 0.04, .32), (0.06, 0.09, .40), (0.19, 0.19, .32), (0.25, 0.26, .25)],
                 (0.265, 0.29, .135), (.15, .034, 0, .5), (.27, .09, .10, 118), (0.04, .13, 0.02)),
    "tailorbird": Bird([(-0.17, 0.0, .09), (-0.08, 0.04, .20), (0.04, 0.11, .25), (0.14, 0.21, .20), (0.19, 0.29, .16)],
                       (0.205, 0.315, .092), (.155, .034, 4, .25), (.33, .055, .05, 128), (0.02, .19, 0.02)),
    "bulbul": Bird([(-0.16, -0.08, .10), (-0.06, 0.0, .22), (0.05, 0.12, .27), (0.13, 0.25, .22), (0.17, 0.34, .16)],
                   (0.19, 0.37, .088), (.085, .042, -4, .3), (.41, .075, .10, 236), (0.03, .09, 0.02),
                   crest=[(0.24, 0.42), (0.17, 0.50), (0.09, 0.60), (0.10, 0.46), (0.12, 0.37)]),
    "magpie-robin": Bird([(-0.16, 0.0, .10), (-0.06, 0.05, .22), (0.05, 0.13, .27), (0.14, 0.24, .22), (0.18, 0.33, .16)],
                         (0.20, 0.355, .088), (.10, .038, 2, .15), (.43, .07, .085, 146), (0.02, .17, 0.02)),
    "blackbird": Bird([(-0.19, 0.0, .10), (-0.08, 0.04, .23), (0.05, 0.10, .28), (0.16, 0.18, .23), (0.22, 0.25, .18)],
                      (0.24, 0.275, .095), (.11, .044, 0, .15), (.38, .08, .10, 188), (0.02, .16, 0.02)),
    "dove": Bird([(-0.20, 0.0, .11), (-0.08, 0.03, .22), (0.07, 0.08, .28), (0.18, 0.15, .22), (0.24, 0.23, .125), (0.265, 0.28, .10)],
                 (0.285, 0.305, .066), (.068, .024, -10, .35), (.42, .085, .12, 189), (0.04, .06, 0.03), foot=0.055),
    "egret": Bird([(-0.27, -0.04, .05), (-0.17, 0.01, .115), (-0.03, 0.08, .155), (0.08, 0.145, .105), (0.14, 0.20, .056), (0.125, 0.265, .040),
                   (0.105, 0.33, .038), (0.13, 0.40, .036), (0.175, 0.43, .036)],
                  (0.20, 0.435, .029), (.135, .024, -8, .05), (.075, .05, .04, 205), (-0.03, .33, 0.0), foot=0.085),
}


def unit(name):
    """The parts of a bird in units of its own length, its feet on y = 0: body, bill, legs and the map of points."""
    b = BIRDS[name]
    s = np.array(b.spine, float)
    fine = sh.spline(s[:, :2], 14)
    k = np.linspace(0, len(s) - 1, len(fine))
    wide = np.interp(k, np.arange(len(s)), s[:, 2])
    wide = np.convolve(np.pad(wide, 6, mode="edge"), np.ones(13) / 13, mode="valid")
    hx, hy, r = b.head
    tl, a0, a1, ang = b.tail
    tail = sh.place([(-0.08, a0 / 2), (tl, a1 / 2), (tl * 1.02, a1 * 0.25), (tl * 0.985, 0), (tl * 1.02, -a1 * 0.25), (tl, -a1 / 2), (-0.08, -a0 / 2)],
                    s[0, :2], ang)
    parts = [sh.tube(fine, wide), oval(hx, hy, r), tail]
    if b.crest:
        parts.append(sh.spline(b.crest, 6, closed=True))
    grain = 0.0035
    body = sh.union(parts, grain, 1.6 if name == "egret" else 2.4, step=0.009)
    bl, bd, ba, droop = b.bill
    n = np.linspace(0, 1, 9)
    top = np.stack([n * bl, bd / 2 * (1 - n**1.7) - droop * bd * n**2], axis=1)
    low = np.stack([n * bl, -bd / 2 * (1 - n**1.4) - droop * bd * n**2], axis=1)
    root = (hx + 0.86 * r * np.cos(np.radians(ba)), hy + 0.86 * r * np.sin(np.radians(ba)) - 0.06 * r)
    bill = sh.place(np.vstack([top, low[::-1][1:]]), root, ba)
    lx, leg, lean = b.legs
    under = min(p[1] for p in body if abs(p[0] - lx) < 0.03)
    ground = under - leg
    legs = []
    for dx in (0.0, 0.075 if name != "egret" else 0.05):
        x = lx + dx
        knee = (x - 0.045 * min(1.0, leg / 0.12), under - 0.42 * leg)
        ankle = (x + lean, ground)
        legs.append([(x, under + 0.03), knee, ankle])
        legs.append([(ankle[0] - 0.4 * b.foot, ground), ankle, (ankle[0] + b.foot, ground)])
    tip = bill[8]
    end = np.array(s[0, :2]) + tl * np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
    path = np.vstack([[end], fine, [(hx, hy)], [tip]])
    if name == "egret":            # the neck is stretched for the measurement of the length
        path = np.vstack([[end], fine, [(hx, hy)], [tip]])
    size = float(np.hypot(*np.diff(sh.spline(path, 1), axis=0).T).sum())
    move = lambda p: (np.asarray(p, float) - (0, ground)) / size
    return {"body": move(body), "bill": move(bill), "legs": [move(q) for q in legs], "move": move, "size": size,
            "eye": move((hx + 0.28 * r, hy + 0.12 * r)), "head": (move((hx, hy)), r / size)}


_CACHE = {}


def parts(name):
    if name not in _CACHE:
        _CACHE[name] = unit(name)
    return _CACHE[name]


class put:
    """A bird of the length s with its feet at (x, y). `flip` turns its head to the left, `turn` tilts it."""

    def __init__(self, c, name, x, y, s, flip=False, turn=0.0):
        self.c, self.p, self.at, self.s, self.flip, self.turn = c, parts(name), (x, y), s, flip, turn

    def q(self, pts):
        """Points in units of the length, feet on 0, put on the canvas."""
        return sh.place(np.asarray(pts, float), self.at, self.turn, self.s, self.flip)

    def r(self, pts):
        """Points in the units in which the bird was designed, put on the canvas."""
        return self.q(self.p["move"](pts))

    def legs(self, color="ink", width=None):
        for q in self.p["legs"]:
            self.c.path(self.q(q), color=color, width=width or max(0.8, min(1.6, 0.9 * self.s)))

    def shadow(self, fill="ink", legs=True):
        """The bird as a silhouette."""
        if legs:
            self.legs(color=fill if isinstance(fill, str) else "ink")
        self.c.polygon(self.q(self.p["bill"]), fill=fill, color=None)
        self.c.polygon(self.q(self.p["body"]), fill=fill, color=None)

    def body(self, fill, width=0.9, bill=DARK, legs="ink"):
        self.legs(color=legs)
        self.c.polygon(self.q(self.p["bill"]), fill=bill, color="ink", width=0.6)
        self.c.polygon(self.q(self.p["body"]), fill=fill, color="ink", width=width)

    def eye(self, r=0.018, fill="ink", ring=None):
        e = self.q([self.p["eye"]])[0]
        self.c.polygon(oval(*e, r * self.s, n=20), fill=fill, color=ring, width=0.5)

    def patch(self, *pts, fill=RED, color=None, width=0.6, n=8, sharp=False):
        """A patch of colour, its points in the design units of the bird, cut to the outline of the bird."""
        p = np.asarray(pts, float) if sharp else closed(*pts, n=n)
        self.c.polygon(clip(self.r(p), self.q(self.p["body"])), fill=fill, color=color, width=width)

    def stroke(self, *pts, color="ink", width=0.7):
        self.c.spline(self.r(pts), color=color, width=width, cap="round")


def clip(poly, outline):
    """A patch drawn over the edge of a bird, with each point that lies outside moved to the nearest point of the edge."""
    p = sh.resample(np.asarray(poly, float), n=90, closed=True)
    edge = np.asarray(outline, float)
    out = ~np.asarray(sh.inside(edge, p), bool)
    if out.any():
        d = ((p[out][:, None, :] - edge[None, :, :]) ** 2).sum(axis=2)
        p[out] = edge[d.argmin(axis=1)]
    return p
