"""Helpers of the figures of M2, Chapter 5. One unit of a canvas is one inch on paper (call inch(c) first).

Mol draws a structure from a short text, as in F3 and M1. disc is a carbon atom with its number, chain a row of them,
scale a kitchen scale, dough a bowl of dough, bottle a bottle with a balloon, flask a flask of Pasteur, carp and turtle
the animals of the last section. Enzymes are plum; the two carbons that leave as gas have the accent."""

import math
import re

import numpy as np
from _m2_map import coin, inch, metabolic_map, square
from bhb.figlib import BACK, Canvas, tint

__all__ = ["coin", "inch", "metabolic_map", "square"]

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
RED, ENZ = "accent", "protein"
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


def chapter_map(c, stops, width=5.1, r=0.34, last="protein", gap=0.07, drop=0.0):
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


def blob(c, x, y, w=0.62, h=0.8, notch="right", k=0.72):
    """An enzyme as a round body of w by h with a notch on one side."""
    s = 1 if notch == "right" else -1
    pts = [(0.44, 0.26), (0.30, 0.46), (-0.10, 0.50), (-0.44, 0.34), (-0.50, -0.05), (-0.38, -0.40), (0.02, -0.50),
           (0.34, -0.42), (0.46, -0.22), (0.26, -0.10), (0.24, 0.12)]
    c.spline([(x + s * w * u, y + h * v) for u, v in pts], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, k),
             layer=BACK)


class Graph:
    """A graph in a box of w by h inches with its lower left corner at `at`. g(x, y) is a point of the data."""

    def __init__(self, c, w, h, xr, yr, xticks=(), yticks=(), xlabel="", ylabel="", at=(0.0, 0.0), names=None, log=False):
        self.c, self.w, self.h, self.xr, self.yr, self.at, self.log = c, w, h, xr, yr, at, log
        x, y = at
        for t in yticks:
            q = self(xr[0], t)
            c.path([q, (x + w, q[1])], color="light", width=0.5, layer=BACK)
            word = r"10^{%d}" % round(math.log10(t)) if log and t > 1 else f"{t:g}"
            c.label((x, q[1]), word, pos="left", size="footnotesize", gap=3, tick=True)
        for i, t in enumerate(xticks):
            q = self(t, yr[0])
            c.path([q, (q[0], y - 0.04)], color="ink", width=0.7)
            if names:
                lines(c, (q[0], y - 0.05), names[i], pos="below", gap=2)
            else:
                c.label((q[0], y - 0.03), f"{t:g}", pos="below", size="footnotesize", gap=2, tick=True)
        c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=0.8)
        if xlabel:
            c.text((x + w / 2, y - 0.20), xlabel, pos="below", size="small", gap=0)
        if ylabel:
            c.text((x - 0.30, y + h + 0.06), ylabel, pos="above right", size="small", gap=0)

    def __call__(self, x, y):
        (x0, x1), (y0, y1) = self.xr, self.yr
        if self.log:
            y, y0, y1 = math.log10(y), math.log10(y0), math.log10(y1)
        return np.array([self.at[0] + self.w * (x - x0) / (x1 - x0), self.at[1] + self.h * (y - y0) / (y1 - y0)])


# ------------------------------------------------------------------------------------------------ things of the chapter
GAS = "accent"  # carbon 3 and carbon 4, which leave as gas
CRUST = "membrane"  # the brown of dough


def disc(c, p, n="", r=0.085, on=False, color=None, fill=None):
    """A carbon atom with its number. on=True: one of the two that leave as gas."""
    col = color or (GAS if on else "ink")
    c.circle(p, r, fill=fill or tint(col, 0.55 if on else 0.90), color=col, width=0.9)
    if n != "":
        c.label(p, str(n), pos="center", color="ink")


def chain(c, at, numbers, gap=0.21, r=0.085, on=(3, 4), upright=False, color=None):
    """A row of carbon atoms that begins at `at`; gives back their places by number."""
    out, last = {}, None
    for k, n in enumerate(numbers):
        p = (at[0], at[1] - k * gap) if upright else (at[0] + k * gap, at[1])
        if last is not None:
            u = np.subtract(p, last) / np.hypot(*np.subtract(p, last))
            c.path([np.add(last, r * u), np.subtract(p, r * u)], color="ink", width=1.1)
        out[n], last = p, p
    for n, p in out.items():
        disc(c, p, n, r, n in on, color)
    return out


def scale(c, at, word, w=1.25):
    """A kitchen scale with the middle of its foot at `at` and `word` on its display."""
    x, y = at
    c.path([(x - 0.40 * w, y), (x + 0.40 * w, y), (x + 0.34 * w, y + 0.27), (x - 0.34 * w, y + 0.27)], closed=True,
           fill=tint("ink", 0.88), color="ink", width=0.9)
    c.rounded_rect(x - 0.27 * w, y + 0.05, x + 0.27 * w, y + 0.215, 0.03, fill="white", color="ink", width=0.7)
    c.label((x, y + 0.132), word, pos="center")
    c.path([(x - 0.06 * w, y + 0.27), (x - 0.06 * w, y + 0.32)], color="ink", width=0.9)
    c.path([(x + 0.06 * w, y + 0.27), (x + 0.06 * w, y + 0.32)], color="ink", width=0.9)
    c.rounded_rect(x - 0.46 * w, y + 0.32, x + 0.46 * w, y + 0.36, 0.015, fill=tint("ink", 0.80), color="ink", width=0.8)
    return y + 0.36


def dough(c, at, w=1.25, risen=False, dots=True):
    """A bowl of dough with the middle of its foot at `at`; risen=True: a dome over the edge with twice the volume."""
    x, y = at
    h = 0.56 * w
    fill = tint(CRUST, 0.72)
    wall = ((0.0, 0.27), (0.03, 0.27), (0.42, 0.43), (1.0, 0.50))  # height, half width

    def half(t):
        for (t0, a0), (t1, a1) in zip(wall, wall[1:]):
            if t <= t1:
                return a0 + (a1 - a0) * (t - t0) / (t1 - t0)

    level = 1.0 if risen else 0.62
    sides = [(half(t), t) for t in (level, 0.42, 0.03)]
    if risen:
        top = [(-0.5, 1.0), (-0.53, 1.08), (-0.43, 1.28), (-0.22, 1.44), (0.0, 1.49), (0.22, 1.44), (0.43, 1.28), (0.53, 1.08), (0.5, 1.0)]
    else:
        top = [(-half(0.62), 0.62), (-0.30, 0.69), (0.0, 0.72), (0.30, 0.69), (half(0.62), 0.62)]
    at_ = lambda pts: [(x + u * w, y + v * h) for u, v in pts]
    c.path(at_([(-u, v) for u, v in sides] + [(u, v) for u, v in sides[::-1]]), closed=True, color=None, fill=fill)
    c.spline(at_(top), color="ink", width=1.0, fill=fill)
    c.path(at_([(-0.5, 1), (-0.43, 0.42), (-0.27, 0.03), (-0.27, 0), (0.27, 0), (0.27, 0.03), (0.43, 0.42), (0.5, 1)]), color="ink", width=1.1)
    if dots and risen:
        for u, v, r in ((-0.30, 0.55, 0.032), (-0.12, 0.35, 0.026), (0.10, 0.50, 0.036), (0.28, 0.62, 0.028), (-0.05, 0.78, 0.04),
                        (0.19, 0.99, 0.036), (-0.27, 0.95, 0.036), (0.0, 1.20, 0.038), (-0.22, 1.24, 0.026), (0.30, 1.21, 0.026),
                        (0.24, 0.27, 0.022), (-0.38, 0.76, 0.02), (0.40, 0.88, 0.02)):
            c.circle((x + u * w, y + v * h), r * w, fill="white", color="ink", width=0.6)


def balloon(c, p, r, color="series1", s=1.0):
    """A balloon with its neck at p; with r under 0.05 it hangs limp, s times its size."""
    x, y = p
    if r <= 0.05:
        limp = ((-0.05, 0), (-0.055, 0.10), (-0.075, 0.20), (0.02, 0.17), (0.10, 0.10), (0.055, 0.03), (0.05, 0))
        c.spline([(x + s * u, y + s * v) for u, v in limp], closed=True, fill=tint(color, 0.55), color=color, width=0.9)
        return
    c.spline([(x - 0.05, y), (x - 0.05, y + 0.05), (x - 0.75 * r, y + 0.06 + 0.45 * r), (x - r, y + 0.08 + 1.05 * r), (x - 0.72 * r, y + 0.08 + 1.75 * r),
              (x, y + 0.08 + 2.05 * r), (x + 0.72 * r, y + 0.08 + 1.75 * r), (x + r, y + 0.08 + 1.05 * r), (x + 0.75 * r, y + 0.06 + 0.45 * r),
              (x + 0.05, y + 0.05), (x + 0.05, y)], closed=True, fill=tint(color, 0.55), color=color, width=0.9)


def bottle(c, at, r=0.0, w=0.44, h=0.95, level=0.5, foam=False, color="series1", s=1.0):
    """A bottle with a balloon of radius r on its neck; the middle of its foot is at `at`."""
    x, y = at
    v = level * h * 0.62
    c.path([(x - w / 2 + 0.02, y + 0.02), (x + w / 2 - 0.02, y + 0.02), (x + w / 2 - 0.02, y + v), (x - w / 2 + 0.02, y + v)],
           closed=True, fill=tint(CRUST, 0.72), color=None)
    if foam:
        for k in range(5):
            c.circle((x - w / 2 + 0.07 + k * (w - 0.14) / 4, y + v + 0.012), 0.032, fill="white", color="muted", width=0.5)
    neck = 0.055 * s
    c.path([(x - neck, y + h), (x - neck, y + 0.80 * h), (x - w / 2, y + 0.64 * h), (x - w / 2, y), (x + w / 2, y),
            (x + w / 2, y + 0.64 * h), (x + neck, y + 0.80 * h), (x + neck, y + h)], color="ink", width=1.0)
    balloon(c, (x, y + h - 0.05 * s), r, color, s)


def carp(c, at, s=1.0, flip=False, fill=None, color="ink"):
    """A crucian carp seen from the side, about 1 unit long, with its middle at `at`: a deep body, one long back fin."""
    x, y = at
    m = -1 if flip else 1

    def q(u, v):
        return (x + m * s * u, y + s * v)

    fill = fill or tint(CRUST, 0.62)
    fin = tint(CRUST, 0.35)
    c.spline([q(0.12, 0.25), q(0.03, 0.36), q(-0.14, 0.31), q(-0.24, 0.24), q(-0.25, 0.14), q(-0.05, 0.19)], closed=True, color=color, width=0.7, fill=fin)
    c.spline([q(-0.30, 0.05), q(-0.42, 0.17), q(-0.53, 0.24), q(-0.47, 0.02), q(-0.53, -0.20), q(-0.42, -0.13), q(-0.30, -0.05)],
             closed=True, color=color, width=0.7, fill=fin)
    c.path([q(-0.14, -0.17), q(-0.24, -0.30), q(-0.26, -0.13)], closed=True, color=color, width=0.7, fill=fin)
    c.path([q(0.10, -0.23), q(0.03, -0.35), q(0.00, -0.23)], closed=True, color=color, width=0.7, fill=fin)
    c.spline([q(0.48, -0.03), q(0.38, 0.10), q(0.22, 0.21), q(0.05, 0.25), q(-0.14, 0.19), q(-0.33, 0.065), q(-0.33, -0.065),
              q(-0.14, -0.18), q(0.05, -0.245), q(0.24, -0.21), q(0.40, -0.11)], closed=True, color=color, width=1.0, fill=fill)
    c.spline([q(0.27, 0.165), q(0.215, 0.02), q(0.25, -0.18)], color=color, width=0.9)
    c.circle(q(0.365, 0.03), 0.026 * s, fill="ink", color="ink", width=0.4)
    c.path([q(0.475, -0.045), q(0.43, -0.055)], color=color, width=0.8)


def turtle(c, at, s=1.0, color="ink"):
    """A painted turtle seen from the side, about 1 unit long, with the middle of its lower shell at `at`."""
    x, y = at

    def q(u, v):
        return (x + s * u, y + s * v)

    skin, shell = tint("ink", 0.70), tint("wall", 0.45)
    c.spline([q(0.33, 0.10), q(0.45, 0.15), q(0.55, 0.16), q(0.60, 0.09), q(0.54, 0.03), q(0.42, 0.02), q(0.32, 0.0)], closed=True, color=color, width=0.9, fill=skin)
    for u in (0.24, -0.27):
        c.spline([q(u - 0.07, 0.02), q(u - 0.03, -0.10), q(u + 0.02, -0.16), q(u + 0.13, -0.16), q(u + 0.10, -0.08), q(u + 0.08, 0.02)],
                 closed=True, color=color, width=0.9, fill=skin)
    c.path([q(-0.38, 0.04), q(-0.52, -0.02), q(-0.37, 0.0)], closed=True, color=color, width=0.8, fill=skin)
    c.spline([q(-0.42, 0.02), q(-0.36, 0.17), q(-0.18, 0.28), q(0.02, 0.31), q(0.22, 0.25), q(0.36, 0.12), q(0.40, 0.03)], color=color,
             width=1.1, fill=shell)
    c.path([q(-0.42, 0.03), q(0.40, 0.03), q(0.34, -0.05), q(-0.35, -0.05)], closed=True, color=color, width=1.0, fill=tint("wall", 0.70))
    for u, v in ((-0.22, 0.262), (-0.02, 0.312), (0.18, 0.268)):
        c.path([q(u, v - 0.01), q(u * 1.15 + 0.01, 0.03)], color=color, width=0.6)
    c.circle(q(0.53, 0.115), 0.012 * s, fill="ink", color="ink", width=0.3)


def flask(c, at, w=0.6, level=0.62, neck="swan"):
    """A round flask of Pasteur; the middle of its foot is at `at`."""
    x, y = at
    r = w / 2
    a = math.asin(max(-1, min(1, 2 * level - 1)))
    pts = [(x + r * math.cos(t), y + r + r * math.sin(t)) for t in np.linspace(math.pi - a, 2 * math.pi + a, 30)]
    c.path(pts, closed=True, fill=tint(CRUST, 0.70), color=None)
    b = math.radians(76)
    pts = [(x + r * math.cos(t), y + r + r * math.sin(t)) for t in np.linspace(math.pi - b, 2 * math.pi + b, 40)]
    top = y + 2 * r
    c.path([(x - r * math.cos(b), top + 0.30 * w), *pts, (x + r * math.cos(b), top + 0.30 * w)], color="ink", width=1.0)


def carbons(c, at, spec, numbers, b=0.32, on=(3, 4), r=0.088, **kw):
    """A structure whose carbon atoms are discs: `spec` as in Mol, with the carbon n called Cn."""
    m = Mol(c, at, spec, b=b, **kw)
    for n in numbers:
        disc(c, tuple(m[f"C{n}"]), n, r, n in on)
    return m


def glow(c, p, r=0.10):
    """A pale ground behind a hydrogen that came from NADH."""
    c.circle(tuple(p), r, fill=tint("water", 0.62), color=None, layer=BACK)
