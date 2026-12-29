"""Helpers of the figures of M2, Chapter 6, "The citric acid cycle". One unit of a drawing is one inch on the page.

The map and the shapes of the carriers come from `_m2_map.py`. `Mol` draws a structure from a short text and is a copy of the one in
figs/F3/_f3_kit.py. `ribbon` is a copy of the one in figs/M1/_m1_05.py and reads data/M2/citrate-synthase/extract. A carbon atom is
a disc: full in the accent colour or in ink when the eye must follow it, open when it was there before."""

import csv
import math
import re
from functools import cache
from pathlib import Path

import numpy as np
from _m2_map import coin, diamond, hexa, inch, metabolic_map, square  # noqa: F401
from bhb.figlib import BACK, tint
from bhb.figlib.mol.protein import _bands, _runs  # noqa: F401
from bhb.figlib.tikz import MAIN

DATA = Path(__file__).resolve().parents[2] / "data" / "M2" / "citrate-synthase" / "extract"
GREY = "#B3B9C2"
PT = 1 / 72.27  # inches in a point
BOND = 0.2  # the length of a bond, in inches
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


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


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


# ------------------------------------------------------------------------------------------------ small things
def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def disc(c, p, tone=None, r=0.055, word=""):
    """A carbon atom: full in `tone`, or open for a carbon that was there before."""
    c.circle(p, r, n=32, fill=tone or "white", color=tone or "ink", width=0.9, layer=5)
    if word:
        c.label(p, word, pos="center", color="white" if tone else "ink")


def dots(c, mol, names, tone=None, r=0.042):
    """Discs on the carbon atoms of a structure."""
    for n in names.split():
        disc(c, mol[n], tone, r)


def pie(c, p, share=0.0, tone="accent", r=0.1):
    """A carbon atom of which the share `share` of all molecules has the label."""
    c.circle(p, r, n=48, fill="white", color="ink", width=0.9, layer=5)
    if share >= 1:
        c.circle(p, r, n=48, fill=tone, color=tone, width=0.9, layer=6)
    elif share > 0:
        t = np.radians(90 - np.linspace(0, 360 * share, 40))
        q = np.vstack([p, np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1)])
        c.path(q, closed=True, fill=tone, color=tone, width=0.4, layer=6)


def turn(c, x, y, r, a0, a1, arrow="->", **kw):
    """An arrow round (x, y) from the angle a0 to a1 in degrees; a1 below a0 is clockwise."""
    t = np.radians(np.linspace(a0, a1, 40))
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), arrow=arrow, **kw)


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **{"arrow": "->", **kw})


def rod(c, pts, color, width):
    """A thick line with round ends."""
    it = c.path(pts, color=color, width=width, layer=MAIN)
    if it is not None:
        it["cap"] = "round"


# ------------------------------------------------------------------------------------------------ the coordinates
@cache
def _rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@cache
def chain(entry, name="A"):
    """One chain: the numbers of its residues, kind (H, E, C), segment, alpha carbons and the ways of its C=O bonds."""
    r = [q for q in _rows("backbone.csv") if q["structure"] == entry and q["chain"] == name]
    ca = np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])
    ox = np.array([[float(q[k]) for k in ("ox", "oy", "oz")] for q in r])
    mid = np.vstack([(ca[1:] + ca[:-1]) / 2, ca[-1:]])
    co = ox - mid
    co /= np.maximum(np.linalg.norm(co, axis=1), 1e-9)[:, None]
    return {"number": np.array([int(q["number"]) for q in r]), "kind": "".join(q["kind"] for q in r),
            "number_of": {int(q["number"]): i for i, q in enumerate(r)},
            "domain": [q["domain"] for q in r], "ca": ca, "co": co}


@cache
def atoms(entry, group, name="A"):
    """The atoms of a haem or of a side chain: elements and positions."""
    r = [q for q in _rows("atoms.csv") if q["structure"] == entry and q["group"] == group and q["chain"] == name]
    return [q["element"] for q in r], np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])


def rot(ax=0.0, ay=0.0, az=0.0):
    """Turn about x, then about y, then about z, in degrees."""
    a, b, g = (math.radians(v) for v in (ax, ay, az))
    x = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    z = np.array([[math.cos(g), -math.sin(g), 0], [math.sin(g), math.cos(g), 0], [0, 0, 1]])
    return z @ y @ x


def frame(right, up):
    """The turn that lays the direction `right` along x and `up` as near to y as it can."""
    x = np.asarray(right, float) / np.linalg.norm(right)
    y = np.asarray(up, float) - np.dot(up, x) * x
    y /= np.linalg.norm(y)
    return np.stack([x, y, np.cross(x, y)])


# ------------------------------------------------------------------------------------------------ the ribbon
def bonds(elements, xyz):
    gap = np.linalg.norm(xyz[:, None] - xyz, axis=2)
    metal = np.array([e.upper() == "FE" for e in elements])
    reach = np.where(metal[:, None] | metal, 2.3, 1.85)
    return list(zip(*np.nonzero(np.triu(gap < reach, 1)), strict=True))


def ribbon(c, chains, turn, at, s, small=(), centre=None, edge=0.4, pale=0.0, cue=0.26):
    """Draw chains as ribbons. chains is a list of (dict with ca, co, kind, colour of each residue or one colour, base tint).
    small is a list of (elements, positions, colour, half width). s is the inches for 0.1 nm. Gives back the function
    that lays a point of the entry on the page."""
    mid = np.concatenate([ch[0]["ca"] for ch in chains]).mean(0) if centre is None else np.asarray(centre, float)
    at = np.asarray(at, float)

    def page(p):
        q = (np.atleast_2d(np.asarray(p, float)) - mid) @ turn.T
        return at + s * q[:, :2] if np.ndim(p) > 1 else (at + s * q[0, :2])

    todo = []
    for ch, colour, base in chains:
        ca, co = (ch["ca"] - mid) @ turn.T, ch["co"] @ turn.T
        if isinstance(colour, str):
            todo += [(z, "band", q, side, colour, k) for z, q, side, k in _bands(ca, co, ch["kind"], base)]
            continue
        # one colour for each stretch of residues: (first index, last index, colour)
        for a, b, col in colour:
            b2 = min(b + 1, len(ca) - 1)
            todo += [(z, "band", q, side, col, k) for z, q, side, k in _bands(ca[a:b2 + 1], co[a:b2 + 1], ch["kind"][a:b + 1] + "C" * (b2 - b), base)]
    zs = [t[0] for t in todo]
    near, far = max(zs), min(zs)
    for el, xyz, colour, half in small:
        p = (xyz - mid) @ turn.T
        for i, j in bonds(el, xyz):
            todo.append(((p[i, 2] + p[j, 2]) / 2, "stick", (p[i], p[j]), half, colour, 0.0))
        for i, e in enumerate(el):
            if e.upper() == "FE":
                todo.append((p[i, 2] + 0.8, "iron", p[i], half, colour, 0.0))
    for z, what, q, side, colour, base in sorted(todo, key=lambda t: t[0]):
        k = min(0.93, base + pale + (0.20 if side == -1 else 0.0) + cue * (near - z) / max(near - far, 12.0))
        line = tint(colour, min(0.75, 0.0 + pale))
        if what == "stick":
            a, b = (at + s * v[:2] for v in q)
            rod(c, [a, b], colour, 2 * side * s * 72.27)
        elif what == "iron":
            c.circle(at + s * q[:2], 1.25 * s, fill=tint("energy", 0.25), color="ink", width=0.5, layer=MAIN)
        elif side == 0:
            p = q[0][:, :2]
            a, b = p[0] - p[1], p[-1] - p[-2]
            p2 = np.vstack([p[:1] + 0.2 * a / max(np.hypot(*a), 1e-9), p[1:-1], p[-1:] + 0.2 * b / max(np.hypot(*b), 1e-9)])
            c.path(at + s * p, color=line, width=0.9 * s * 72.27 + 2 * edge, layer=MAIN)
            c.path(at + s * p2, color=tint(colour, k), width=0.9 * s * 72.27, layer=MAIN)
        else:
            body, edges = q
            f = tint(colour, k)
            c.path(at + s * body[:, :2], color=f, width=0.2, closed=True, fill=f, layer=MAIN)
            for e in edges:
                c.path(at + s * e[:, :2], color=line, width=edge, layer=MAIN)
    return page
