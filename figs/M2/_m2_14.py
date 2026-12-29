"""Helpers of the figures of M2, Chapter 14, "Amino acids and nucleotides". One unit of a drawing is one inch on the page.

The map comes from `_m2_map.py`. Mol draws a structure from a short text. PURINE and PYRIMIDINE are the places of the ring
atoms, in bonds, by their numbers."""

import math
import re

import numpy as np
from _m2_map import inch  # noqa: F401
from bhb.figlib import BACK, tint

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
GREY, PALE = "#B3B9C2", "#F4F5F7"
MAIZE = "#D9A520"
HALF_WIDTH = {"C": 3.0, "O": 3.1, "N": 3.1, "S": 2.3, "P": 2.7, "H": 3.3, "R": 3.0}
PURINE = {
    "C4": (0.0, -0.5), "C5": (0.0, 0.5), "C6": (-0.866, 1.0), "N1": (-1.732, 0.5), "C2": (-1.732, -0.5),
    "N3": (-0.866, -1.0), "N7": (0.951, 0.809), "C8": (1.539, 0.0), "N9": (0.951, -0.809),
}
PURINE_BONDS = "N1-C2 C2-N3 N3-C4 C4-C5 C5-C6 C6-N1 C5-N7 N7-C8 C8-N9 N9-C4".split()
PYRIMIDINE = {
    "N1": (0.0, -1.0), "C2": (-0.866, -0.5), "N3": (-0.866, 0.5), "C4": (0.0, 1.0), "C5": (0.866, 0.5), "C6": (0.866, -0.5),
}
PYRIMIDINE_BONDS = "N1-C2 C2-N3 N3-C4 C4-C5 C5-C6 C6-N1".split()


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    kw.setdefault("arrow", "->")
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **kw)


def atom(c, p, s, r=0.1, fill="white", color="ink", words="ink", number=None):
    """A ring atom as a disc with its letter, and with its number in the ring as a small index."""
    c.circle(p, r, n=36, fill=fill, color=color, width=0.9, layer=5)
    if s:
        index = f"_{{{number}}}" if number else ""
        c.label(p, r"\smash{\mathrm{" + s + index + r"}}\vphantom{H}", pos="center", color=words)


def ring(c, at, b, tones, letters=True, r=0.1, plan=PURINE, bonds=PURINE_BONDS, number=True, only=None):
    """The ring of a purine or a pyrimidine as discs. tones: atom -> (fill, colour of the edge, colour of the letters).
    only: the atoms that are there already. Gives back the places."""
    at = np.asarray(at, float)
    xy = {n: at + b * np.asarray(p) for n, p in plan.items()}
    here = [n for n in plan if only is None or n in only]
    for bond in bonds:
        p, q = bond.split("-")
        if p in here and q in here:
            c.segment(xy[p], xy[q], width=1.2, layer=3)
    for n in here:
        fill, edge, words = tones.get(n, ("white", "ink", "ink"))
        atom(c, xy[n], n[0] if letters else "", r, fill, edge, words, n[1:] if number else None)
    return xy


def sugar(c, p, r=0.12, phosphates=1, side=-1):
    """Ribose phosphate: a pentagon with one or more small discs."""
    x, y = p
    pts = [(x + r * math.cos(math.radians(90 + 72 * k)), y + r * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    for k in range(phosphates):
        c.circle((x + side * (r + 0.06 + 0.1 * k), y), 0.05, n=20, fill=tint("energy", 0.7), color="energy", width=0.8, layer=4)
    c.path(pts, closed=True, fill="white", color="ink", width=1.0, layer=5)


def needles(c, x, y, s=1.0, color="ink", seed=3, n=9):
    """A heap of thin crystals."""
    rs = np.random.RandomState(seed)
    for _ in range(n):
        a, u, v = rs.uniform(0, math.pi), rs.uniform(-0.12, 0.12) * s, rs.uniform(-0.1, 0.1) * s
        d = 0.2 * s * np.array([math.cos(a), math.sin(a)])
        k = 0.014 * np.array([-math.sin(a), math.cos(a)])
        m = np.array([x + u, y + v])
        pts = [m - d, m - 0.8 * d + k, m + 0.8 * d + k, m + d, m + 0.8 * d - k, m - 0.8 * d - k]
        c.path(pts, closed=True, fill="white", color=color, width=0.7)


def tag(c, p, words, half, color="protein", high=0.1):
    """The name of an enzyme in a rounded box."""
    x, y = p
    c.rounded_rect(x - half, y - high, x + half, y + high, 0.05, fill=tint(color, 0.85), color=color, width=0.9, layer=4)
    c.text(p, words)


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

    def number(self, n, text, angle, r=0.13, **kw):
        """A small number or a Greek letter beside an atom."""
        self.c.label(self.off(n, angle, r), text, pos="center", **kw)
