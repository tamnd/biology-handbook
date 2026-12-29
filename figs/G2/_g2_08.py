"""Helpers of the figures of G2, Chapter 8, "Translation". One unit of a drawing is one inch on the page.

RNA is teal, protein is plum, an amino acid is a rust-red bead, and a ribosome is two pale rounded bodies with the small
one below the message. A base has its letter and the colour of its kind. Mol draws a structure from a short text, as in
Volume F3."""


import csv
import math
import os
import re

import numpy as np
from bhb.figlib import BACK, style
from bhb.figlib import tint as named_tint

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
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


def tint(color, k):
    """The colour mixed with the share k of white, for a name of the palette and for a hex colour."""
    return "#" + style.tint(color, k) if color.startswith("#") else named_tint(color, k)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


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


def _split(s):
    """A label of an atom as (what stands before the element, the element, what stands after it)."""
    m = re.match(r"^(-OO|O2(?=N)|\+?(?:H\d*)?)(Br|Cl|Nu|[A-GI-Z])(.*)$", s) or re.match(r"^()(H)(.*)$", s)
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


# ------------------------------------------------------------------------------------------------ colours
OLD, OLD2 = "#4F6389", "#8FA1C4"
RNA = "#0D9488"
POL = "#5B1766"
AMINO = "#A1381B"
SALT = "#2493B8"
BODY, BODY2 = tint("#4F6389", 0.86), tint("#4F6389", 0.76)
PALE = tint("muted", 0.86)
FAINT = tint("muted", 0.93)
STRAND = 2.6  # the width of a strand, in points
BASE = {"A": tint("series1", 0.5), "U": tint("series2", 0.5), "G": tint("series3", 0.5), "C": tint("series4", 0.5)}


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def tipped(c, pts, color=RNA, width=STRAND, size=0.09, **kw):
    """A strand whose last point is its 3' end: a line with a solid half-open head."""
    pts = np.asarray(pts, float)
    d = pts[-1] - pts[-2]
    d = d / np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    c.path([*pts[:-1], pts[-1] - 0.7 * size * d], color=color, width=width, **kw)
    c.polygon([pts[-1], pts[-1] - size * d + 0.62 * size * n, pts[-1] - size * d - 0.62 * size * n], fill=color, color=color, width=0.3)


def end(c, p, n, pos="center", color="ink", **kw):
    """The mark 5' or 3' at an end of a strand."""
    c.label(p, rf"{n}^{{\prime}}", pos=pos, color=color, **kw)


def arcs(x, y, r, a, b, n=48):
    """Points of an arc from the angle a to the angle b, in degrees."""
    t = np.radians(np.linspace(a, b, max(3, int(n * abs(b - a) / 360) + 2)))
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


def rows(folder, name):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), folder, "extract", name)
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


# ------------------------------------------------------------------------------------------------ the parts of translation
def tile(c, x, y, letter, w=0.17, h=0.2, up=True, k=None):
    """A base as a tile with its letter."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.03, fill=k or BASE[letter], color="ink", width=0.5)
    c.text((x, y), r"\strut " + letter, size="footnotesize")


def ribosome(c, x, y, s=1.0, layer=BACK, wide=1.0):
    """A ribosome on a message at the height y: the large part above, the small part below."""
    t = np.linspace(0, 2 * math.pi, 40, endpoint=False)
    big = np.stack([0.36 * np.cos(t) * (1 + 0.05 * np.cos(3 * t)), 0.27 * np.sin(t) * (1 + 0.05 * np.sin(2 * t))], axis=1)
    small = np.stack([0.31 * np.cos(t), 0.13 * np.sin(t) * (1 + 0.1 * np.cos(2 * t))], axis=1)
    big[:, 1] = np.maximum(big[:, 1], -0.22)
    c.spline(np.array([x, y - 0.11 * s]) + s * small * (wide, 1), closed=True, fill=BODY2, color=OLD, width=0.9, layer=layer)
    c.spline(np.array([x, y + 0.24 * s]) + s * big * (wide, 1), closed=True, fill=BODY, color=OLD, width=0.9, layer=layer)


def beads(c, pts, r=0.035, color=AMINO, first=False):
    """A chain of amino acids, one bead for each."""
    pts = np.asarray(pts, float)
    if len(pts) > 1:
        c.path(pts, color=color, width=0.8)
    for k, p in enumerate(pts):
        c.circle(p, r, n=18, fill=tint(color, 0.35 if k or not first else 0.0), color=color, width=0.5)


def trna(c, x, y, h=0.8, lean=1, wide=0.34, color=RNA, width=4.2, k=0.45, load=None, tip=True):
    """A small tRNA as an L that stands on its anticodon at (x, y). Its other tip points right for lean=1 and left
    for lean=-1. The place of that tip is returned."""
    u = h * 0.86
    pts = [(x, y), (x, y + u - 0.09), (x + lean * 0.09, y + u), (x + lean * wide, y + u)]
    c.path(pts, color=color, width=width + 1.6)
    c.path(pts, color=tint(color, k), width=width)
    c.circle((x, y), 0.036 * width / 4.2, n=20, fill=color, color=color, width=0.4)
    q = np.array([x + lean * (wide + 0.1), y + u])
    if tip:
        c.path([pts[-1], q], color=color, width=1.2)
    if load:
        c.circle(q, 0.06, n=24, fill=load, color=AMINO, width=0.7)
    return q
