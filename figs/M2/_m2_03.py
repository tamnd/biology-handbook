"""Helpers of the figures of M2, Chapter 3. One unit of a canvas is one inch on paper (call inch(c) first).

Mol draws a structure from a short text, as in F3 and M1. nicotinamide is the ring of NAD, blob an enzyme, candle and
sitter the two under the glass domes, tube a tube of Thunberg, dye methylene blue. The map of the volume and the shapes
of the carriers come from _m2_map. Sugar is series1, the acids of the citric acid cycle series2, fat series3; the
enzyme is plum, and the hydrogen that moves is series5."""

import math
import re

import numpy as np
from bhb.figlib import BACK, Canvas, tint

from _m2_map import diamond, metabolic_map, square  # noqa: F401

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
RED, SUGAR, ACID, FAT, ENZ = "series5", "series1", "series2", "series3", "protein"
OILY, POLAR, PLUS, MINUS = (tint(f"series{k}", 0.5) for k in (1, 2, 3, 4))
HALF_WIDTH = {
    "C": 3.0,
    "O": 3.1,
    "N": 3.1,
    "S": 2.3,
    "P": 2.7,
    "H": 3.3,
    "R": 3.0,
    "X": 2.9,
    "I": 1.6,
    "F": 2.6,
    "Br": 4.6,
    "Cl": 4.4,
    "Nu": 5.6,
    "B": 2.8,
    "L": 2.7,
    "A": 3.0,
    "D": 3.2,
    "E": 2.7,
    "Z": 2.8,
    "W": 4.2,
    "Y": 2.8,
}


def inch(c, k=1.0):
    """Fix the scale of the canvas: one unit is one inch, or k inches where a strip has to fit the line."""
    c.scale_for = lambda width, height: (2.54 * k, 2.54 * k)
    return c


class Part(Canvas):
    """A part of a canvas with its own origin (and scale s): the point p of the part lies at `at` + s p."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0):
        super().__init__()
        self.base, self.at, self.s, self.items = c, np.asarray(at, float), s, c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, float) * self.s)

    def circle(self, c, r, **kw):
        return self.base.circle(self.at + self.s * np.asarray(c, float), r * self.s, **kw)

    def arc(self, c, r, a0, a1, **kw):
        return self.base.arc(self.at + self.s * np.asarray(c, float), r * self.s, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        (x, y), s = self.at, self.s
        return self.base.rounded_rect(x + s * x0, y + s * y0, x + s * x1, y + s * y1, r * s, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def f(s):
    """A chemical formula in TeX: f("CH3-NH3+"), f("OPO3^2-"). A minus sign between two letters is a bond, at the
    end it is a charge."""
    s = s.replace("'", r"^{\prime}")
    s = re.sub(r"\^(\d[+-])$", r"^{\1}", s)
    s = re.sub(r"(?<![\^{\d])([+-])$", r"^{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)([+-])$", r"_{\1}^{\2}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)}])-(?=[A-Z(])", "{-}", s)
    return r"\mathrm{" + s.replace("=", "{=}").replace("#", r"{\equiv}") + "}"


def chem(c, p, s, pos="center", **kw):
    """A formula as a label."""
    c.label(p, f(s), pos=pos, **kw)


def _split(s):
    """A label of an atom as (what stands before the element, the element, what stands after it)."""
    m = re.match(r"^(-OO|\+?(?:H\d*)?)(Br|Cl|Nu|[A-GI-Z])(.*)$", s) or re.match(r"^()(H)(.*)$", s)
    return m.groups()


def _wide(s):
    """The width in points of the letters s of a formula at 9 pt."""
    return sum(
        3.4 if ch.isdigit() else 4.4 if ch in "+-" else 0 if ch in "^{}'" else 4.2 if ch.islower() else 6.3 for ch in s
    )


def _tex(s):
    s = re.sub(r"(?<=[A-Za-z)])(\d+)([+-])$", r"_{\1}^{\2}", s)
    s = re.sub(r"\^?(\d[+-])$", r"^{\1}", s) if "^" in s and "_" not in s else s
    s = re.sub(r"(?<!\^\{)(?<!\d)([+-])$", r"^{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", s)
    s = re.sub(r"^([+-])", r"{}^{\1}", s)
    return r"\smash{\mathrm{" + ("{}" if s.startswith("^") else "") + s + r"}}\vphantom{H}"


class Mol:
    """A structure. `spec` has one atom in each part: "C1 0,0; C2 C1 30; O:OH C2 -30 =". An atom has a name, a label
    after a colon (carbon has none, another atom its element), then its place in bonds or its parent with the angle of
    the bond, the kind of the bond and its length. The kinds are - = # and > (a solid wedge, wide at the new atom),
    / (a hashed wedge), ~ (a dashed part bond), 0 (no line). `rings` has the bonds that close rings: "C6-C1 C2=C3".
    `hi` has the atoms and bonds in the colour of the arrows: "O C2=O"."""

    def __init__(
        self,
        c,
        at,
        spec,
        rings="",
        b=BOND,
        hi="",
        tone=RED,
        base="ink",
        side=None,
        turn=0.0,
        flip=False,
        width=LINE,
        centre="",
        bare=False,
    ):
        self.c, self.at, self.b, self.width = c, np.asarray(at, float), b, width
        self.xy, self.word, self.bonds = {}, {}, []
        self.side = side or {}
        self.centre = centre.split()
        for part in spec.split(";"):
            t = part.split()
            if not t:
                continue
            name, _, word = t[0].partition(":")
            el = re.match(r"[A-Z][a-z]?", name).group(0)
            self.word[name] = "" if bare else word or ("" if el == "C" else el)
            if "," in t[1]:
                self.xy[name] = np.array([float(v) for v in t[1].split(",")]) * b * (-1 if flip else 1, 1)
                continue
            angle = math.radians((180 - float(t[2]) if flip else float(t[2])) + turn)
            kind = t[3] if len(t) > 3 else "-"
            far = float(t[4]) if len(t) > 4 else 1.0
            self.xy[name] = self.xy[t[1]] + far * b * np.array([math.cos(angle), math.sin(angle)])
            if kind != "0":
                self.bonds.append((t[1], name, kind))
        for r in rings.split():
            p, kind, q = re.match(r"(\w+)([-=#>/~])(\w+)", r).groups()
            self.bonds.append((p, q, kind))
        lit = set(hi.split())
        self.color = {n: tone if n in lit else base for n in self.xy}
        self.bcolor = {}
        for p, q, _ in self.bonds:
            on = any(f"{u}{k}{v}" in lit for k in "-=#>/~" for u, v in ((p, q), (q, p)))
            self.bcolor[p, q] = tone if on else base
        self.shape = {(p, q): k for p, q, k in self.bonds}
        for p, q, kind in self.bonds:
            self._bond(p, q, kind)
        for n in self.xy:
            self._atom(n)

    def __getitem__(self, n):
        return self.at + self.xy[n]

    def mid(self, p, q, t=0.5):
        """The point at the fraction t of the bond from p to q."""
        return self[p] + t * (self[q] - self[p])

    def off(self, n, angle, r=0.13):
        """The point at the distance r (inches) from an atom."""
        a = math.radians(angle)
        return self[n] + r * np.array([math.cos(a), math.sin(a)])

    def _reach(self, n, d):
        """How far (inches) the letters of the atom n reach along the unit vector d, with a small gap."""
        if not self.word[n]:
            return 0.0
        pre, el, post = _split(self.word[n])
        half = HALF_WIDTH.get(el, 3.0)
        side = self.side.get(n)
        left = half + (_wide(pre) if not side else 0)
        right = half + (_wide(post) if not side else 0)
        up = 3.6 + (9.5 if side == "above" else 0)
        down = 3.6 + (9.5 if side == "below" else 0)
        tx = (right if d[0] > 0 else left) / max(abs(d[0]), 1e-6)
        ty = (up if d[1] > 0 else down) / max(abs(d[1]), 1e-6)
        return (min(tx, ty) + 2.0) * PT

    def _bond(self, p, q, kind):
        a, b = self[p], self[q]
        t = (b - a) / np.linalg.norm(b - a)
        n = np.array([-t[1], t[0]])
        a, b = a + self._reach(p, t) * t, b - self._reach(q, -t) * t
        col, w = self.bcolor[p, q], self.width

        def line(u, v, **kw):
            self.c.path([u, v], color=col, width=w, **kw)

        if kind == ">":
            self.c.path([a, b + 0.032 * n, b - 0.032 * n], color=col, width=0.4, fill=col, closed=True)
        elif kind == "/":
            k = max(4, round(np.linalg.norm(b - a) / 0.032))
            for s in np.linspace(0.08, 1, k):
                m = a + s * (b - a)
                line(m + 0.034 * s * n, m - 0.034 * s * n)
        elif kind == "~":
            line(a, b, dash="dashed")
        elif kind == "#":
            for s in (-0.036, 0, 0.036):
                line(a + s * n, b + s * n)
        elif kind == "=":
            gap = 0.042
            near = [self[v if u in (p, q) else u] for u, v, _ in self.bonds if ((u in (p, q)) != (v in (p, q)))]
            mid = (self[p] + self[q]) / 2
            lean = sum(np.sign(round(float((r - mid) @ n), 6)) for r in near)
            ends = [any({u, v} & {e} and {u, v} != {p, q} for u, v, _ in self.bonds) for e in (p, q)]
            if f"{p}={q}" in self.centre or not all(ends) or not lean and not near:
                line(a + gap / 2 * n, b + gap / 2 * n)
                line(a - gap / 2 * n, b - gap / 2 * n)
            else:
                s = np.sign(lean) or 1.0
                ring = self._ring(p, q)
                if ring is not None:
                    s = np.sign((ring - mid) @ n)
                cut_a, cut_b = (0 if self.word[e] else 0.035 for e in (p, q))
                line(a, b)
                line(a + s * gap * n + cut_a * t, b + s * gap * n - cut_b * t)
        else:
            line(a, b)

    def _ring(self, p, q):
        """The centre of the smallest ring with the bond p to q, or None."""
        near = {}
        for u, v, _ in self.bonds:
            near.setdefault(u, []).append(v)
            near.setdefault(v, []).append(u)
        paths = [[p]]
        while paths and len(paths[0]) < 8:
            new = []
            for way in paths:
                for v in near[way[-1]]:
                    if v == q and len(way) > 1:
                        return np.mean([self[x] for x in [*way, q]], axis=0)
                    if v not in way and v != q:
                        new.append([*way, v])
            paths = new
        return None

    def _atom(self, n):
        if not self.word[n]:
            return
        pre, el, post = _split(self.word[n])
        p, col, half = self[n], self.color[n], HALF_WIDTH.get(el, 3.0)
        side = self.side.get(n)
        self.c.label(p, _tex(el), pos="center", color=col)
        if side:
            rest = pre + post
            sign = rest[-1] if rest[-1:] in "+-" and len(rest) > 1 else ""
            rest = rest[:-1] if sign else rest
            self.c.label(p, _tex(rest), pos=side, color=col, gap=3.6)
            if sign:
                self.c.label(p, _tex("^" + sign if False else sign), pos="right", color=col, gap=half - 1.2)
            return
        if pre:
            self.c.label(p, _tex(pre), pos="left", color=col, gap=half - (1.6 if pre[-1].isdigit() else 1.2))
        if post:
            self.c.label(p, _tex(post), pos="right", color=col, gap=half - 1.2)

    def lone(self, n, *angles, r=None, color="ink", single=False):
        """A lone pair on the atom n at each angle (one dot if single); gives back the place of the last one."""
        out = None
        for angle in angles:
            a = math.radians(angle)
            d = np.array([math.cos(a), math.sin(a)])
            out = self[n] + (r or self._reach(n, d) + 0.025) * d
            dots(self.c, out, angle, color, single)
        return out


def dots(c, p, angle=90.0, color="ink", single=False, r=1.25):
    """The two dots of a lone pair at p, seen from its atom at `angle`."""
    a = math.radians(angle + 90)
    d = 0.026 * np.array([math.cos(a), math.sin(a)])
    for q in [p] if single else [np.asarray(p) - d, np.asarray(p) + d]:
        c.point(q, color=color, r=r)


def _bow(p, q, bend, n=None):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    far = np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bend * np.array([-d[1], d[0]]) / far
    n = n or max(3, min(12, int((far + 1.5 * abs(bend)) / 0.12)))
    t = np.linspace(0, 1, n + 1)[:, None]
    return (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q


def push(c, p, q, bend=0.15, color=RED, width=1.0, **kw):
    """The curved arrow of a pair of electrons from p to q. It bows by `bend` inches to the left of its way."""
    c.spline(_bow(p, q, bend), color=color, width=width, arrow="->", **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.07, **kw):
    """A box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.96), color=color, width=width, **{"layer": BACK, **kw})


def chapter_map(c, stops, width=5.1, r=0.34, last="ink", gap=0.07, drop=0.0):
    """The stops of a chapter in one row: a round picture for each, an arrow to the next one, and the title under it.
    A stop is (title, icon) or (title, icon, colour); icon(part, colour) draws in inches in the round of radius r. The
    last stop has the colour `last`, and stands `drop` inches lower."""
    pitch = width / len(stops)
    r = min(r, pitch / 2 - 0.07)
    for i, (title, icon, *own) in enumerate(stops):
        end = i == len(stops) - 1
        x, y, y0 = i * pitch, -drop if end else 0.0, 0.0
        color = own[0] if own else last if end else "ink"
        c.circle((x, y), r, color=color, width=1.0)
        icon(Part(c, (x, y)), color)
        if i:
            d = np.array([pitch, y - y0]) / math.hypot(pitch, y - y0)
            c.arrow(
                np.array([x - pitch, y0]) + (r + 0.03) * d, np.array([x, y]) - (r + 0.03) * d, color="muted", width=0.9
            )
        lines(c, (x, y - r - gap), title, pos="below", gap=0)


# ------------------------------------------------------------------------------------------------ things of the chapter
BLUE, CLEAR = tint("series1", 0.30), tint("ink", 0.95)
SKIN, SHIRT, CLOTH = "#e8c4a0", tint("series4", 0.45), tint("ink", 0.45)


def ring_places(names, r=1.0):
    """The atoms of a ring of six as a text for Mol, for bonds of length 1; the first one stands at the top."""
    return "; ".join(
        f"{n} {r * math.cos(math.radians(90 - 60 * k)):.4f},{r * math.sin(math.radians(90 - 60 * k)):.4f}"
        for k, n in enumerate(names)
    )


def nicotinamide(c, at, full=False, b=0.27, amide=True, **kw):
    """The ring of NAD, or of NADH with full=True. Carbon C4 stands at the top, the nitrogen with the rest R of the
    molecule at the bottom."""
    spec = ring_places(("C4", "C3", "C2", f"N1:{'N' if full else 'N+'}", "C6", "C5")) + "; R1:R N1 270"
    if amide:
        spec += "; C7 C3 30; O7:O C7 90 =; N7:NH2 C7 -30"
    if full:
        spec += "; H1:H C4 135; H2:H C4 45"
        rings, hi = "C4-C3 C3=C2 C2-N1 N1-C6 C6=C5 C5-C4", "H1 C4-H1"
    else:
        spec += "; H2:H C4 90"
        rings, hi = "C4=C3 C3-C2 C2=N1 N1-C6 C6=C5 C5-C4", ""
    return Mol(c, at, spec, rings, b=b, **{"width": 1.1, "hi": hi, **kw})


def blob(c, x, y, w=0.62, h=0.8, k=0.72, **kw):
    """An enzyme as a round body of w by h with a shallow notch at the top."""
    pts = [(-0.50, 0.10), (-0.42, 0.42), (-0.26, 0.48), (-0.14, 0.34), (0.0, 0.29), (0.14, 0.34), (0.26, 0.48),
           (0.42, 0.42), (0.50, 0.08), (0.44, -0.34), (0.16, -0.50), (-0.18, -0.48), (-0.45, -0.32)]
    c.spline([(x + w * u, y + h * v) for u, v in pts], closed=True,
             **{"color": ENZ, "width": 0.9, "fill": tint(ENZ, k), "layer": BACK, **kw})


def dye(c, at, r=0.085, full=False):
    """Methylene blue as its three rings: blue when it is empty, without colour when it holds electrons."""
    x, y = at
    for k in (-1, 0, 1):
        q = [(x + k * r * math.sqrt(3) + r * math.sin(math.radians(60 * j)), y + r * math.cos(math.radians(60 * j)))
             for j in range(6)]
        c.path(q, closed=True, color="ink", width=0.8, fill="white" if full else tint("series1", 0.15))


def flame(c, x, y, h):
    """A flame of the height h with its foot at (x, y)."""
    for s, col in ((1.0, "#f0a63c"), (0.55, "#fbe3a6")):
        q = [(0, 0), (-0.17, 0.12), (-0.20, 0.32), (-0.08, 0.66), (0.0, 1.0), (0.09, 0.64), (0.20, 0.32), (0.17, 0.12)]
        c.spline([(x + s * h * u, y + s * h * v) for u, v in q], closed=True, color="series2", width=0.6, fill=col)


def candle(c, x, y, h=0.6, w=0.2, light=0.34):
    """A burning candle on a small plate, with its foot at (x, y)."""
    c.rounded_rect(x - 1.3 * w, y, x + 1.3 * w, y + 0.05, 0.02, fill=tint("ink", 0.75), color="ink", width=0.7)
    c.rounded_rect(x - w / 2, y + 0.05, x + w / 2, y + 0.05 + h, 0.03, fill="#f7efdc", color="ink", width=0.8)
    c.path([(x, y + 0.05 + h), (x, y + 0.11 + h)], color="ink", width=1.0)
    flame(c, x, y + 0.08 + h, light)


def limb(c, pts, width, col):
    """An arm or a leg: a thick line with a thin dark edge and round ends."""
    r = width / 2 / 72.27
    for w, tone, a in ((width + 1.4, "ink", r + 0.7 / 72.27), (width, col, r)):
        c.path(pts, color=tone, width=w)
        for p in pts:
            c.circle(p, a, fill=tone, color=None)


def sitter(c, x, y):
    """A person on a stool, seen from the side, looking to the left; the feet stand at the height y, near x."""

    def q(*pts):
        return [(x + a, y + b) for a, b in pts]

    c.path(q((0.13, 0.52), (0.50, 0.52)), color="ink", width=2.6)
    for a, b in ((0.18, 0.14), (0.45, 0.49)):
        c.path(q((a, 0.50), (b, 0.0)), color="ink", width=1.4)
    limb(c, q((0.30, 0.62), (-0.08, 0.63), (-0.09, 0.10)), 8.0, CLOTH)
    c.spline(q((-0.03, 0.09), (-0.05, 0.0), (-0.28, 0.0), (-0.26, 0.06), (-0.14, 0.10)), closed=True, color="ink", width=0.7,
             fill="ink")
    c.spline(q((0.18, 0.56), (0.17, 0.85), (0.16, 1.10), (0.24, 1.21), (0.38, 1.19), (0.46, 1.02), (0.47, 0.75), (0.43, 0.56)),
             closed=True, color="ink", width=0.8, fill=SHIRT)
    c.path(q((0.29, 1.18), (0.28, 1.30)), color=SKIN, width=5.5)
    c.circle((x + 0.26, y + 1.42), 0.135, fill=SKIN, color="ink", width=0.8)
    c.path(q((0.135, 1.44), (0.095, 1.39), (0.14, 1.375)), color="ink", width=0.8, fill=SKIN)
    c.spline(q((0.17, 1.52), (0.24, 1.59), (0.36, 1.57), (0.42, 1.45), (0.38, 1.33), (0.33, 1.38), (0.31, 1.48), (0.24, 1.50)),
             closed=True, color="ink", width=0.6, fill=tint("ink", 0.2))
    c.point((x + 0.185, y + 1.445), color="ink", r=0.9)
    limb(c, q((0.31, 1.06), (0.24, 0.80), (-0.01, 0.74)), 5.5, SHIRT)
    c.circle((x - 0.03, y + 0.735), 0.045, fill=SKIN, color="ink", width=0.6)


def dome(c, x, y, w, h):
    """A glass dome of the width w and the height h that stands at the height y, with its middle at x."""
    a = np.linspace(180, 0, 40)
    r = w / 2
    arch = [(x + r * math.cos(math.radians(t)), y + h - 0.8 * r + 0.8 * r * math.sin(math.radians(t))) for t in a]
    c.path([(x - r, y), *arch, (x + r, y)], closed=True, color="muted", width=1.3, fill=tint("series1", 0.93), layer=BACK)
    c.circle((x, y + h + 0.055), 0.055, fill=tint("series1", 0.93), color="muted", width=1.1)
    shine = [(x - 0.86 * r * math.cos(math.radians(t)), y + h - 0.8 * r + 0.68 * r * math.sin(math.radians(t))) for t in range(12, 48, 6)]
    c.path(shine, color="white", width=2.4)


def tube(c, x, y, liquid, bits=None, h=1.15, w=0.32, level=0.52, steam=False):
    """A tube of Thunberg: a round bottom at the height y, a side arm that is closed, and a stopper."""
    r = w / 2
    bottom = [(x + r * math.cos(math.radians(t)), y + r + r * math.sin(math.radians(t))) for t in range(180, 361, 10)]
    c.path([(x - r, y + level), *bottom, (x + r, y + level)], closed=True, color=None, fill=liquid)
    for i, (a, b) in enumerate(((-0.07, 0.07), (0.05, 0.06), (-0.01, 0.14), (0.08, 0.15), (-0.09, 0.17)) if bits else ()):
        d = 0.035
        c.path([(x + a - d, y + b - d * 0.6), (x + a + d, y + b - d * (0.2 * i - 0.2)), (x + a + 0.6 * d, y + b + d),
                (x + a - d, y + b + 0.6 * d)], closed=True, color="ink", width=0.4, fill=bits)
    c.path([(x - r, y + h), (x - r, y + r), *bottom, (x + r, y + h)], color="ink", width=1.0)
    c.path([(x - r, y + level), (x + r, y + level)], color="muted", width=0.6)
    c.path([(x + r, y + h - 0.20), (x + r + 0.13, y + h - 0.20), (x + r + 0.13, y + h - 0.12), (x + r, y + h - 0.12)], color="ink",
           width=0.9)
    c.path([(x - r - 0.01, y + h - 0.07), (x + r + 0.01, y + h - 0.07), (x + r + 0.04, y + h + 0.10), (x - r - 0.04, y + h + 0.10)],
           closed=True, color="ink", width=0.8, fill=tint("ink", 0.62))


def log_place(v, x0, x1, lo, hi):
    """The place of the value v on an axis in factors of ten from lo at x0 to hi at x1."""
    return x0 + (x1 - x0) * math.log10(v / lo) / math.log10(hi / lo)
