"""Helpers of the figures of M1, Chapter 14. One unit of a canvas is one inch on paper (call inch(c) first).

Mol draws a structure from a short text and push the curved arrow of a pair of electrons, as in F3 and M1, Chapter 12.
ribbon draws the chains of data/M1/hiv-protease with sticks for the small molecules, sorted by depth. In the figures the
enzyme is plum, the substrate series1 and the inhibitor series2; an electron arrow and a bond that is cut are series5."""

import csv
import math
import re
from pathlib import Path

import numpy as np
from bhb.figlib import BACK, Canvas, tint
from bhb.figlib.mol.protein import _bands
from bhb.figlib.tikz import MAIN

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
RED, SUB, INH, ENZ = "series5", "series1", "series2", "protein"
DATA = Path(__file__).resolve().parents[2] / "data" / "M1" / "hiv-protease" / "extract"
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


# ------------------------------------------------------------------------------------------------ parts of an enzyme
def body(c, x, y, s=1.0, k=0.75, site=True, extra=False, color=ENZ):
    """The enzyme as a rounded body with a square-shouldered cleft at its top (site) and a notch at its right (extra)."""
    p = [(-0.50, 0.17), (-0.20, 0.17)]
    p += [(-0.17, -0.06), (0.17, -0.06)] if site else []
    p += [(0.20, 0.17), (0.50, 0.17)]
    p += [(0.50, -0.02), (0.36, -0.07), (0.36, -0.21), (0.50, -0.26)] if extra else []
    p += [(0.50, -0.36), (-0.50, -0.36)]
    c.polygon([(x + s * u, y + s * v) for u, v in p], fill=tint(color, k), color=color, width=0.9)


def plug(c, x, y, s=1.0, color=SUB, k=0.5):
    """A molecule that fills the cleft of body()."""
    p = [(-0.145, -0.04), (0.145, -0.04), (0.17, 0.12), (0.12, 0.22), (-0.12, 0.22), (-0.17, 0.12)]
    c.polygon([(x + s * u, y + s * v) for u, v in p], fill=tint(color, k), color=color, width=0.9)


def wedge(c, x, y, s=1.0, color=INH, k=0.45):
    """An inhibitor that fills the notch of body(extra=True)."""
    p = [(0.375, -0.085), (0.375, -0.195), (0.50, -0.24), (0.60, -0.14), (0.50, -0.04)]
    c.polygon([(x + s * u, y + s * v) for u, v in p], fill=tint(color, k), color=color, width=0.9)


def rod(c, pts, color, width):
    """A thick line with round ends."""
    it = c.path(pts, color=color, width=width, layer=MAIN)
    if it is not None:
        it["cap"] = "round"


# ------------------------------------------------------------------------------------------------ coordinates
def _rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def chain(name):
    """One half of the protease: numbers, kinds, alpha carbons and the ways of the C=O bonds."""
    r = [q for q in _rows("chains.csv") if q["chain"] == name]
    return {"number": [int(q["number"]) for q in r], "kind": "".join(q["kind"] for q in r),
            "ca": np.array([[float(q[k]) for k in "xyz"] for q in r]),
            "co": np.array([[float(q[k]) for k in "uvw"] for q in r])}


def group(residue, chain_name=None):
    """The atoms of a residue: names and places."""
    r = [q for q in _rows("atoms.csv") if q["residue"] == residue and chain_name in (None, q["chain"])]
    return [q["atom"] for q in r], np.array([[float(q[k]) for k in "xyz"] for q in r])


def frame(right, up):
    """The turn that lays the direction `right` along x and `up` as near to y as it can."""
    x = np.asarray(right, float) / np.linalg.norm(right)
    y = np.asarray(up, float) - np.dot(up, x) * x
    y /= np.linalg.norm(y)
    return np.stack([x, y, np.cross(x, y)])


def bonds(elements, xyz):
    gap = np.linalg.norm(xyz[:, None] - xyz, axis=2)
    return list(zip(*np.nonzero(np.triu(gap < 1.85, 1)), strict=True))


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
    zs = [t[0] for t in todo] or [0.0]
    near, far = max(zs), min(zs)
    for el, xyz, colour, half in small:
        p = (xyz - mid) @ turn.T
        for i, j in bonds(el, xyz):
            todo.append(((p[i, 2] + p[j, 2]) / 2, "stick", (p[i], p[j]), half, colour, 0.0))
        for i, e in enumerate(el):
            if e[0] in "ON" and len(el) > 1 or len(el) == 1:
                todo.append((p[i, 2] + 0.6, "dot", p[i], half, "energy" if e[0] == "O" else "dna", 0.0))
    for z, what, q, side, colour, base in sorted(todo, key=lambda t: t[0]):
        k = min(0.93, base + pale + (0.20 if side == -1 else 0.0) + cue * (near - z) / max(near - far, 12.0))
        line = tint(colour, min(0.75, 0.0 + pale))
        if what == "stick":
            a, b = (at + s * v[:2] for v in q)
            rod(c, [a, b], colour, 2 * side * s * 72.27)
        elif what == "dot":
            c.circle(at + s * q[:2], 1.35 * side * s, fill=colour, color="white", width=0.3, layer=MAIN)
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


# ------------------------------------------------------------------------------------------------ graphs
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
