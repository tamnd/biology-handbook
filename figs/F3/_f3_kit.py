"""Helpers that all chapters of F3 share. One unit of the canvas is one inch on paper (call inch(c) first).

Mol draws a structure from a short text, with letters that stand clear of the bonds; push is the curved arrow of a pair
of electrons and fish the one of a single electron; lines sets words on several lines; chapter_map is a row of stops."""

import math
import re

import numpy as np
from bhb.figlib import Canvas, tint

CODE = "F3"
PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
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


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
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


# ------------------------------------------------------------------------------------------------ words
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


# ------------------------------------------------------------------------------------------------ molecules
DRAWN = []  # all molecules of the figure, so that a test can read them back


class Mol:
    """A structure. `spec` has one atom in each part: "C1 0,0; C2 C1 30; O:OH C2 -30 =". An atom has a name, a label
    after a colon (carbon has none, another atom its element), then its place in bonds or its parent with the angle of
    the bond, the kind of the bond and its length. The kinds are - = # and > (a solid wedge, wide at the new atom),
    / (a hashed wedge), ~ (a dashed part bond), 0 (no line). `rings` has the bonds that close rings: "C6-C1 C2=C3".
    `hi` has the atoms and bonds in the accent colour: "O C2=O"."""

    def __init__(
        self,
        c,
        at,
        spec,
        rings="",
        b=BOND,
        hi="",
        tone="accent",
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
        DRAWN.append(self)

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

    def patch(self, names, color="accent", k=0.78, r=0.12, wide=None):
        """A tint behind the atoms of a group. An atom with letters gets room for them."""
        spots = []
        for n in names.split():
            spots.append(self[n])
            if self.word[n] and not self.side.get(n):
                pre, _, post = _split(self.word[n])
                spots += [self[n] - ((_wide(pre)) * PT, 0), self[n] + ((_wide(post)) * PT, 0)]
            elif self.side.get(n):
                spots.append(self[n] + (0, 0.13 if self.side[n] == "above" else -0.13))
        return patch(self.c, spots, color, k, r)

    def number(self, n, text, angle, r=0.13, **kw):
        """A small number or a Greek letter beside an atom."""
        self.c.label(self.off(n, angle, r), text, pos="center", **kw)


def _turn(u, v):
    return u[0] * v[1] - u[1] * v[0]


def patch(c, spots, color="accent", k=0.78, r=0.12):
    """The hull of round spots, filled with a tint."""
    from bhb.figlib import BACK

    q = np.vstack(
        [
            np.asarray(p) + r * np.array([[math.cos(t), math.sin(t)] for t in np.linspace(0, 2 * math.pi, 24)])
            for p in spots
        ]
    )
    q = q[np.lexsort((q[:, 1], q[:, 0]))]
    hull = []
    for run in (q, q[::-1]):
        part = []
        for p in run:
            while len(part) > 1 and _turn(part[-1] - part[-2], p - part[-2]) <= 1e-12:
                part.pop()
            part.append(p)
        hull += part[:-1]
    c.path(hull, color=None, fill=tint(color, k), closed=True, layer=BACK)


def dots(c, p, angle=90.0, color="ink", single=False, r=1.25):
    """The two dots of a lone pair at p, seen from its atom at `angle`."""
    a = math.radians(angle + 90)
    d = 0.026 * np.array([math.cos(a), math.sin(a)])
    for q in [p] if single else [np.asarray(p) - d, np.asarray(p) + d]:
        c.point(q, color=color, r=r)


def spot(p, r=0.1):
    """A round spot, as the letters of a figure cover it."""
    return np.asarray(p, float), r


# ------------------------------------------------------------------------------------------------ arrows
def _bow(p, q, bend, n=None):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    far = np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bend * np.array([-d[1], d[0]]) / far
    n = n or max(3, min(12, int((far + 1.5 * abs(bend)) / 0.12)))
    t = np.linspace(0, 1, n + 1)[:, None]
    return (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q


def push(c, p, q, bend=0.15, color="accent", width=1.0, **kw):
    """The curved arrow of a pair of electrons from p to q. It bows by `bend` inches to the left of its way."""
    c.spline(_bow(p, q, bend), color=color, width=width, arrow="->", **kw)


def fish(c, p, q, bend=0.15, color="accent", width=1.0):
    """The curved arrow of one electron: half a head, on the outer side of the bow."""
    pts = _bow(p, q, bend, 8)
    c.spline(pts, color=color, width=width)
    t = pts[-1] - pts[-2]
    t = t / np.linalg.norm(t)
    n = np.array([-t[1], t[0]]) * (1 if bend > 0 else -1)
    q = np.asarray(q, float)
    c.path([q + 0.012 * t, q - 0.085 * t + 0.045 * n, q - 0.055 * t], color=color, width=0.4, fill=color, closed=True)


def go(c, x0, x1, y, over="", under="", color="ink", tone="muted", **kw):
    """The arrow of a reaction, with words over it and under it."""
    c.arrow((x0, y), (x1, y), color=color, width=1.0, **kw)
    _notes(c, (x0 + x1) / 2, y, over, under, tone, 0.03)


def both(c, x0, x1, y, over="", under="", color="ink", tone="muted"):
    """The two arrows of an equilibrium."""
    c.arrow((x0, y + 0.035), (x1, y + 0.035), color=color, width=0.9)
    c.arrow((x1, y - 0.035), (x0, y - 0.035), color=color, width=0.9)
    _notes(c, (x0 + x1) / 2, y, over, under, tone, 0.06)


def _notes(c, x, y, over, under, tone, gap):
    for words, pos, s in ((over, "above", 1), (under, "below", -1)):
        if words and words.startswith("$"):
            c.label((x, y + s * gap), words, pos=pos, color=tone)
        elif words:
            lines(c, (x, y + s * gap), words, pos=pos, color=tone)


# ------------------------------------------------------------------------------------------------ frames
def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.07, **kw):
    """A box with round corners."""
    from bhb.figlib import BACK

    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.96), color=color, width=width, **{"layer": BACK, **kw})


def chapter_map(c, stops, width=5.1, r=0.34, last="accent", gap=0.07, drop=0.0):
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


def panels(c, items, foot=None, pitch=1.3, high=1.9, wide=None, middle=0.05):
    """The panels of a summary in one row. A panel is (title, picture, note): the title at the top, the picture in the
    middle, the note in the accent colour at the bottom; `foot` is a line under all of them. picture(part) draws in
    inches around (0, 0)."""
    h, x = high / 2, 0.0
    wide = wide or [pitch] * len(items)
    for (title, picture, note), w in zip(items, wide, strict=True):
        m = x + w / 2
        card(c, x + 0.03, -h, x + w - 0.03, h)
        lines(c, (m, h - 0.07), title, pos="below", gap=0)
        picture(Part(c, (m, middle)))
        if note:
            lines(c, (m, 0.06 - h), note, pos="above", gap=0, color="accent")
        x += w
    if foot:
        lines(c, (x / 2, -h - 0.06), foot, pos="below", color="accent")


def hexagon(c, p, r=0.2, circle=False, color="ink", width=LINE, turn=90.0, fill=None):
    """A ring of six carbon atoms; with circle=True the ring of shared electrons is drawn in it."""
    p = np.asarray(p, float)
    pts = [
        p + r * np.array([math.cos(math.radians(turn + 60 * k)), math.sin(math.radians(turn + 60 * k))])
        for k in range(6)
    ]
    c.polygon(pts, color=color, width=width, fill=fill)
    if circle:
        c.circle(p, 0.6 * r, color=color, width=0.8)
    return pts


def ball(c, p, r, words="", fill="light", k=0.5, color="ink", tcolor="ink", width=0.8):
    """A ball with a letter in it."""
    c.circle(p, r, fill=tint(fill, k), color=color, width=width)
    if words:
        c.label(p, words, pos="center", color=tcolor)


def hill(c, xs, ys, **kw):
    """A smooth line through turning points: it is flat at each of them, as an energy along a reaction."""
    pts = []
    for (x0, y0), (x1, y1) in zip(zip(xs, ys, strict=True), zip(xs[1:], ys[1:], strict=True), strict=False):
        t = np.linspace(0, 1, 25)
        s = (1 - np.cos(np.pi * t)) / 2
        pts += list(np.stack([x0 + (x1 - x0) * t, y0 + (y1 - y0) * s], axis=1))[0 if not pts else 1 :]
    c.curve(pts, **{"width": 1.4, **kw})


def frame(c, wide, high, xlabel=None, ylabel=None, at=(0.0, 0.0)):
    """The two axes of a graph with their words: under the middle, and over the top left."""
    x, y = at
    c.arrow((x, y), (x + wide, y), width=0.9)
    c.arrow((x, y), (x, y + high), width=0.9)
    if ylabel:
        c.text((x - 0.05, y + high + 0.02), ylabel, pos=60)
    if xlabel:
        c.text((x + wide / 2, y - 0.03), xlabel, pos="below")


def tick(c, p, s=0.09, good=True):
    """A tick for right or a cross for wrong."""
    x, y = p
    if good:
        c.polyline([(x - s, y), (x - 0.3 * s, y - 0.7 * s), (x + s, y + s)], color="accent", width=1.6)
    else:
        c.segment((x - 0.75 * s, y - 0.75 * s), (x + 0.75 * s, y + 0.75 * s), color="muted", width=1.6)
        c.segment((x - 0.75 * s, y + 0.75 * s), (x + 0.75 * s, y - 0.75 * s), color="muted", width=1.6)


# ------------------------------------------------------------------------------------------------ models in space
def look(xyz, yaw=0.0, pitch=0.0):
    """Points in space turned about the upright axis (yaw) and then tipped to the reader (pitch), in degrees. The
    result has x to the right, y up, and z towards the reader."""
    a, b = math.radians(yaw), math.radians(pitch)
    ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return np.asarray(xyz, float) @ ry.T @ rx.T


def model(c, at, xyz, els, bonds, scale=0.3, r=None, stick=3.2, fills=None):
    """Balls and sticks. xyz are places in space with z to the reader; the far parts are drawn first. Gives back the
    places on paper. A bond is (i, j) or (i, j, 2)."""
    from bhb.figlib import MAIN

    r = {"C": 0.105, "H": 0.075, "O": 0.105, "N": 0.105, **(r or {})}
    col = {"C": tint("ink", 0.55), "H": "white", "O": tint("energy", 0.3), "N": tint("dna", 0.35), **(fills or {})}
    xyz = np.asarray(xyz, float) * scale
    todo = [(p[2], i) for i, p in enumerate(xyz)] + [(min(xyz[b[0]][2], xyz[b[1]][2]) + 1e-4, b) for b in bonds]
    at = np.asarray(at, float)
    for _, what in sorted(todo, key=lambda t: t[0]):
        if isinstance(what, tuple):
            u, v = xyz[what[0]], xyz[what[1]]
            d = (v - u) / np.linalg.norm(v - u)
            a, b = (u + 0.93 * r[els[what[0]]] * d)[:2], (v - 0.93 * r[els[what[1]]] * d)[:2]
            n = np.array([a[1] - b[1], b[0] - a[0]])
            n = n / max(np.linalg.norm(n), 1e-9)
            for s in (-0.035, 0.035) if len(what) > 2 else (0,):
                c.path([at + a + s * n, at + b + s * n], color="ink", width=stick, layer=MAIN)
                c.path([at + a + s * n, at + b + s * n], color=tint("ink", 0.8), width=stick - 1.2, layer=MAIN)
        else:
            c.circle(at + xyz[what][:2], r[els[what]], fill=col[els[what]], color="ink", width=0.8, layer=MAIN)
    return xyz[:, :2] + at


TETRA = [(0, 0, 0), (0.816, 0.577, 0), (-0.816, 0.577, 0), (0, -0.577, 0.816), (0, -0.577, -0.816)]


def w(part):
    """The width in inches of a figure block of width=part, a little under it, so that the letters keep their size."""
    return round(part * 5.35 - 0.06, 2)


def known(c, at, name, b=BOND, turn=0.0, hi="", flip=False, scale=None, away="", **kw):
    """A molecule of the library as a Mol: `name` is one of mol.small.names(). Its middle stands at `at`. hi="group a|
    group b" gives groups of the library the accent colour. An atom is named by its element and its number."""
    from bhb.figlib.mol import small

    d = small.record(name)
    xy = np.array([a[1:3] for a in d["atoms"]], float)
    xy = xy - (xy.max(0) + xy.min(0)) / 2
    if flip:
        xy = xy * (-1, 1)
    t = math.radians(turn)
    xy = xy @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    size = np.median([np.linalg.norm(xy[e[0]] - xy[e[1]]) for e in d["bonds"]])
    xy = xy / size
    xy = xy - (xy.max(0) + xy.min(0)) / 2
    ids, spec, side = [], [], {}
    for i, (el, _, _, charge, h) in enumerate(d["atoms"]):
        name_ = f"{el}{i}"
        ids.append(name_)
        near = [xy[e[1] if e[0] == i else e[0]] - xy[i] for e in d["bonds"] if i in e[:2]]
        x = sum(v[0] / np.linalg.norm(v) for v in near)
        sign = {0: "", 1: "+", -1: "-"}[charge]
        word = ""
        if el != "C":
            hs = "" if not h else "H" if h == 1 else f"H{h}"
            word = hs + el + sign if hs and x > 0.3 and (len(near) == 1 or x > 0.8) else el + hs + sign
            if hs and len(near) > 1 and abs(x) <= 0.8:
                side[name_] = "below" if sum(v[1] for v in near) > 0 else "above"
        spec.append(f"{name_}{':' + word if word else ''} {xy[i][0]:.5f},{xy[i][1]:.5f}")
    kind = {1: "-", 2: "=", 3: "#"}
    rings = []
    for e in d["bonds"]:
        i, j, order, stereo = (*e, 0)[:4]
        k = kind[order] if not stereo else (">" if (stereo > 0) != flip else "/")
        rings.append(f"{ids[i]}{k}{ids[j]}")
    lit = []
    for g in filter(None, hi.split("|")):
        for members in d["groups"].get(g, []):
            on = [ids[i] for i in members]
            lit += on
            lit += [r for r in rings if all(q in on for q in re.split(r"[-=#>/~]", r))]
    m = Mol(c, at, "; ".join(spec), " ".join(rings), b=b, hi=" ".join(lit), side={**side, **kw.pop("side", {})}, **kw)
    m.ids = ids
    m.groups = {g: [" ".join(ids[i] for i in q) for q in v] for g, v in d["groups"].items()}
    return m


PURINE = {
    "C6": (0, 1),
    "N1": (-0.866, 0.5),
    "C2": (-0.866, -0.5),
    "N3": (0, -1),
    "C4": (0.866, -0.5),
    "C5": (0.866, 0.5),
    "N7": (1.817, 0.809),
    "C8": (2.405, 0),
    "N9": (1.817, -0.809),
}


def adenosine(c, at, n=0, b=BOND, deoxy=False, end="HO", extra="", **kw):
    """Adenosine with a chain of n phosphate groups to the left (n=1 is AMP, 3 is ATP). The base stands over the sugar.
    `at` is the middle of its six-membered ring. The sugar has the atoms CA1 to CA5 and O4, the phosphates PA, PB, PG.
    With n=0, `end` is the group on the fifth carbon (atom O5), and `extra` adds more atoms to the drawing."""
    spec = "; ".join(f"{k} {x},{y}" for k, (x, y) in PURINE.items())
    spec += (
        "; N6:NH2 C6 90; CA1 N9 -80 0; O4 CA1 144; CA4 O4 216; CA3 CA4 288; CA2 CA3 0; CA5 CA4 195 >; O3:HO CA3 -120 /"
    )
    spec += "" if deoxy else "; O2:OH CA2 -60 /"
    rings = "C6=N1 N1-C2 C2=N3 N3-C4 C4=C5 C5-C6 C5-N7 N7=C8 C8-N9 N9-C4 CA2-CA1 CA1>N9"
    ps = "ABG"[:n]
    spec += f"; O5{'' if n else ':' + end} CA5 150"
    last = "O5"
    for i, k in enumerate(ps):
        spec += f"; P{k} {last} 180; O{k}1 P{k} 90 =; O{k}2:O- P{k} -90"
        last = f"O{k}3"
        spec += f"; {last}{':-O' if i == n - 1 else ''} P{k} 180"
    spec = spec.replace(":-O", ":O-") + (f"; {extra}" if extra else "")
    return Mol(c, at, spec, rings, b=b, **kw)


def chair(yaw=-12.0, tip=20.0, up=False):
    """The chair of a ring of six, for bonds of length 1: three lists of six points on paper, the places of the ring
    atoms, and the steps along the axial and the equatorial bonds. Atom 0 is at the right, the next one in front of
    it, and so on round. Atom 0 is a low one, or a high one if `up`."""
    e, ring, axial, equatorial = math.radians(tip), [], [], []

    def flat(p, z):
        return np.array([p[0], p[1] * math.sin(e) + z * math.cos(e)])

    for k in range(6):
        a, s = math.radians(yaw - 60 * k), 1 if (k % 2 == 1) != up else -1
        d = np.array([math.cos(a), math.sin(a)]) * 0.9428
        ring.append(flat(d, s / 6))
        axial.append(flat((0, 0), s))
        equatorial.append(flat(d, -s / 3))
    return ring, axial, equatorial


def glucopyranose(c, at, b=0.4, alpha=False, hydrogens=True, yaw=-12.0, tip=20.0, **kw):
    """The ring of D-glucose in its chair: atoms C1 to C6, O5 in the ring, O1 to O4 and O6, and H1 to H5."""
    ring, axial, equatorial = chair(yaw, tip)
    names, spec = ["C1", "C2", "C3", "C4", "C5", "O5"], []

    def put(name, p):
        spec.append(f"{name} {p[0]:.4f},{p[1]:.4f}")

    links = [f"{p}-{q}" for p, q in zip(names, names[1:] + names[:1], strict=True)]
    for i, n in enumerate(names):
        put(n, ring[i])
        if n == "O5":
            continue
        big, small = (axial, equatorial) if n == "C1" and alpha else (equatorial, axial)
        put("C6" if n == "C5" else f"O{n[1]}:{'HO' if n in 'C2 C3 C4' else 'OH'}", ring[i] + big[i])
        links.append(f"{n}-{'C6' if n == 'C5' else 'O' + n[1]}")
        if hydrogens:
            put(f"H{n[1]}", ring[i] + 0.72 * small[i])
            links.append(f"{n}-H{n[1]}")
    put("O6:OH", ring[4] + equatorial[4] + np.array([0.3, 0.9]))
    return Mol(c, at, "; ".join(spec), " ".join([*links, "C6-O6"]), b=b, **kw)


def fatty(c, at, n, cis=0, b=0.24, tilt=20.0, tail=False, **kw):
    """A fatty acid of n carbon atoms from the left to the right, C1 with its two oxygens. A cis double bond after the
    carbon `cis` lies flat, and the two halves of the chain fall away from it by `tilt` degrees."""
    spec = ["C1 0,0"]
    for k in range(1, n):
        if not cis:
            angle, kind = (30 if k % 2 else -30), "-"
        elif k == cis:
            angle, kind = 0, "="
        elif k < cis:
            angle, kind = tilt + (30 if (cis - k) % 2 else -30), "-"
        else:
            angle, kind = -tilt + (-30 if (k - cis) % 2 else 30), "-"
        spec.append(f"C{k + 1} C{k} {angle} {kind}")
        if k == 1 and not tail:
            spec += [f"O1 C1 {angle + 120} =", f"O2:O- C1 {angle - 120}"]
    return Mol(c, at, "; ".join(spec), b=b, **kw)


# ------------------------------------------------------------------------------------------------ one step at a carbon
def attack(c, at, b=0.42, nu="HO-", lg="X", far=2.1, arms="H H H", arrows=True, inward=True, **kw):
    """A nucleophile at the left of a carbon with a leaving group at the right. The two arrows show the step: a lone
    pair makes the new bond, and the pair of the old bond goes with the leaving group."""
    a1, a2, a3 = arms.split()
    m = Mol(
        c,
        at,
        f"N:{nu} 0,0; C:C N 0 0 {far}; L:{lg} C 0; Q1:{a1} C 106; Q2:{a2} C 222 >; Q3:{a3} C 262 /",
        b=b,
        **{"width": 1.2, **kw},
    )
    m.pair = m.lone("N", 90, color="accent")
    if arrows:
        push(c, m.pair + (0.03, 0.045), m["C"] + (-0.09, 0.07), bend=0.14)
        push(c, m.mid("C", "L", 0.5) + (0, 0.04), m["L"] + (-0.01, 0.1), bend=0.12)
    return m


def halfway(c, at, b=0.42, nu="HO", lg="X", arms="H H H", far=1.25, brackets=True, **kw):
    """The halfway picture of that step: two part bonds on one line, and the three other bonds straight across."""
    a1, a2, a3 = arms.split()
    m = Mol(
        c,
        at,
        f"C:C 0,0; N:{nu} C 180 ~ {far}; L:{lg} C 0 ~ {far}; Q1:{a1} C 90; Q2:{a2} C 250 >; Q3:{a3} C 290 /",
        b=b,
        **{"width": 1.2, **kw},
    )
    for n in "NL":
        c.label(m[n] + (0, 0.08), r"\delta^{-}", pos="above", color="accent", gap=0)
    if brackets:
        (x0, y), (x1, _) = m["N"], m["L"]
        h = 1.3 * b
        for x, s in ((x0 - 0.3, 1), (x1 + 0.22, -1)):
            c.path([(x + 0.06 * s, y + h), (x, y + h), (x, y - h), (x + 0.06 * s, y - h)], color="muted", width=1.0)
    return m


def turned(c, at, b=0.42, nu="HO", arms="H H H", **kw):
    """The product of that step: the new bond at the left, the three other bonds turned over to the right."""
    a1, a2, a3 = arms.split()
    return Mol(
        c, at, f"N:{nu} 0,0; C:C N 0; Q1:{a1} C 74; Q2:{a2} C -42 >; Q3:{a3} C -82 /", b=b, **{"width": 1.2, **kw}
    )
