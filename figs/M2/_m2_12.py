"""Helpers of the figures of M2, Chapter 12, "Building fats and cholesterol". One unit of a drawing is one inch on the page.

Mol draws a structure from a short text, known one of the library, fatty a fatty acid: they are copies of the helpers of F3.
The new parts are the goose, the row of carbon atoms, the synthase (from data/M2/pig-synthase) and the numbers of cholesterol."""

import csv
import math
import os
import re

import numpy as np
from bhb.figlib import BACK, Canvas, tint

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
GREY = "#B3B9C2"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "pig-synthase", "extract")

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


def go(c, x0, x1, y, over="", under="", color="ink", tone="muted", **kw):
    """The arrow of a reaction, with words over it and under it."""
    c.arrow((x0, y), (x1, y), color=color, width=1.0, **kw)
    _notes(c, (x0 + x1) / 2, y, over, under, tone, 0.03)


def _notes(c, x, y, over, under, tone, gap):
    for words, pos, s in ((over, "above", 1), (under, "below", -1)):
        if words and words.startswith("$"):
            c.label((x, y + s * gap), words, pos=pos, color=tone)
        elif words:
            lines(c, (x, y + s * gap), words, pos=pos, color=tone)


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


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def carbon(c, p, hot=False, r=0.075, words="", open_=False):
    """A carbon atom as a disc: full for the one that the eye follows, grey for the others, open for one that leaves."""
    c.circle(p, r, n=32, fill="accent" if hot else "white" if open_ else tint("ink", 0.75), color="accent" if hot else "ink",
             width=0.9, layer=5)
    if words:
        c.label(p, words, pos="center", color="white" if hot else "ink")


def row(c, x, y, marks, step=0.17, r=0.062, zig=0.045):
    """Carbon atoms in a zigzag; marks has 1 for a full one, 0 for a grey one, and - for an open one. Gives back their places."""
    at = [(x + k * step, y + (zig if k % 2 else -zig)) for k in range(len(marks))]
    if len(at) > 1:
        c.path(at, width=1.1, layer=2)
    for p, m in zip(at, marks, strict=True):
        carbon(c, p, m == "1", r, open_=m == "-")
    return at


def maize(c, p, s=1.0, turn=0.0):
    """A grain of maize: a wedge with a round head, 0.17 long at s=1."""
    pts = np.array([(-0.02, -0.08), (0.02, -0.08), (0.055, 0.0), (0.06, 0.05), (0.03, 0.085), (-0.03, 0.085), (-0.06, 0.05), (-0.055, 0.0)])
    a = math.radians(turn)
    pts = pts @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    c.spline(np.asarray(p, float) + s * pts, closed=True, fill="#F2C14E", color="#9A6B12", width=0.8)


def goose(c, at, s=1.0, color="ink", fat=False):
    """A goose from the side, facing left, about 1.5 wide and 1.4 high at s=1: a plain outline with the long neck, the deep
    body and the short legs of a grey goose."""
    at = np.asarray(at, float)

    def P(pts):
        return at + s * np.array(pts, float)

    leg = "#C9782C"
    for x in (-0.02, 0.17):
        c.path(P([(x, -0.3), (x - 0.02, -0.56), (x - 0.17, -0.6)]), color=leg, width=2.2)
        c.path(P([(x - 0.02, -0.56), (x + 0.04, -0.6)]), color=leg, width=2.2)
    body = [(-0.42, 0.72), (-0.5, 0.66), (-0.5, 0.58), (-0.4, 0.52), (-0.36, 0.36), (-0.44, 0.12), (-0.43, -0.12), (-0.27, -0.33),
            (0.05, -0.38), (0.38, -0.26), (0.62, 0.0), (0.88, 0.1), (0.6, 0.18), (0.25, 0.24), (-0.05, 0.2), (-0.2, 0.3), (-0.22, 0.52),
            (-0.26, 0.67), (-0.34, 0.73)]
    c.spline(P(body), closed=True, fill="#E9E6E0", color=color, width=1.2)
    c.spline(P([(-0.12, 0.05), (0.1, 0.12), (0.4, 0.1), (0.72, 0.09), (0.45, -0.1), (0.15, -0.15), (-0.08, -0.08)]), closed=True,
             fill="#CFCAC0", color=color, width=0.9)
    c.path(P([(-0.49, 0.67), (-0.68, 0.59), (-0.5, 0.57)]), closed=True, fill=leg, color=color, width=0.8)
    c.circle(P([(-0.4, 0.65)])[0], 0.018 * s, n=16, fill="ink", color="ink", width=0.3)


def bilayer(c, x0, x1, y, high=0.2, step=0.1, gaps=()):
    """A piece of membrane from x0 to x1 with its middle at y: two rows of heads with their tails. `gaps` are (from, to)."""
    n = round((x1 - x0) / step)
    for k in range(n + 1):
        x = x0 + k * (x1 - x0) / n
        if any(a < x < b for a, b in gaps):
            continue
        for d in (1, -1):
            for dx in (-0.016, 0.016):
                c.segment((x + dx, y + d * (high / 2 - 0.03)), (x + dx, y + d * 0.015), color="#A98B4F", width=0.7, layer=2)
            c.circle((x, y + d * high / 2), 0.034, n=16, fill="#E8D3A2", color="#8A6D32", width=0.6, layer=3)


# ------------------------------------------------------------------------------------------------ the synthase
AXIS, CENTRE = np.array([-0.0132, 0.9636, 0.2671]), np.array([37.11, 66.89, 35.55])  # the two-fold axis of 2VZ8, fitted


def _frame():
    """Unit vectors on paper: across, up along the two-fold axis, and to the reader."""
    pts = np.array([p for ps in _trace().values() for _, p in ps]) - CENTRE
    up = AXIS / np.linalg.norm(AXIS)
    flat = pts - np.outer(pts @ up, up)
    across = np.linalg.eigh(flat.T @ flat)[1][:, 2]
    if across[0] < 0:
        across = -across
    return across, up, np.cross(across, up)


def _trace():
    out = {"A": [], "B": []}
    with open(os.path.join(DATA, "trace.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out[r["chain"]].append((int(r["number"]), np.array([float(r[k]) for k in "xyz"])))
    return out


def sites():
    """The marks of the active sites on paper, in angstroms from the axis: (chain, site) -> (across, up)."""
    across, up, _ = _frame()
    out = {}
    with open(os.path.join(DATA, "sites.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            p = np.array([float(r[k]) for k in "xyz"]) - CENTRE
            out[r["chain"], r["site"]] = np.array([p @ across, p @ up])
    return out


def synthase(c, at, scale, colors, width=1.5):
    """The course of the two chains of 2VZ8, looked at across the two-fold axis; near parts are darker. `scale` is inches
    for an angstrom, `colors` the colour of chain A and of chain B."""
    across, up, front = _frame()
    at = np.asarray(at, float)
    runs = []
    for ch, pts in _trace().items():
        start = 0
        for k in range(1, len(pts) + 1):
            if k == len(pts) or pts[k][0] != pts[k - 1][0] + 1:
                xyz = np.array([p for _, p in pts[start:k]]) - CENTRE
                start = k
                if len(xyz) < 4:
                    continue
                pad = np.vstack([xyz[:1], xyz, xyz[-1:]])
                xyz = (pad[:-2] + 2 * pad[1:-1] + pad[2:]) / 4
                for a in range(0, len(xyz) - 1, 8):
                    q = xyz[a : a + 9]
                    runs.append((float((q @ front).mean()), ch, np.stack([q @ across, q @ up], axis=1)))
    runs.sort(key=lambda r: r[0])
    low, high = runs[0][0], runs[-1][0]
    for z, ch, q in runs:
        c.path(at + scale * q, color=tint(colors[ch], 0.72 - 0.6 * (z - low) / (high - low)), width=width, layer=2)


# ------------------------------------------------------------------------------------------------ cholesterol
# the atoms of the library (PubChem 5997) with the numbers that chemists give to the carbon atoms of cholesterol
NUMBER = dict(enumerate([21, 20, 22, 23, 24, 25, 26, 27, 17, 16, 15, 14, 13, 12, 11, 9, 8, 7, 6, 5, 10, 1, 2, 3, 4, None, 19, 18]))


def cholesterol(c, at, b=BOND, **kw):
    """Cholesterol with wedges only at the OH group and at the methyl groups; the ring bonds are plain."""
    keep = {3, 18, 19, 21}
    old = known(Canvas(), at, "cholesterol", b=b)
    number = {name: NUMBER.get(i) or 0 for i, name in enumerate(old.ids)}
    spec = "; ".join(f"{n}{':HO' if n[0] == 'O' else ''} {old.xy[n][0] / b:.5f},{old.xy[n][1] / b:.5f}" for n in old.ids)
    rings = []
    for (p, q), kind in old.shape.items():
        free = {number[p], number[q]}
        rings.append(f"{p}{kind if kind in '-=' or (free & keep and (0 in free or free & {18, 19, 21})) else '-'}{q}")
    m = Mol(c, at, spec, " ".join(rings), b=b, **kw)
    m.ids = old.ids
    return m


def unit_origin():
    """Which atoms of cholesterol come from the methyl carbon of acetate. An isoprene unit has the carbon atoms c m c m and a
    methyl m (m from the methyl, c from the carboxyl group). Six units give squalene, and the chain is counted from one end."""
    half = [("m", 1), ("c", 2), ("m", 3), ("c", 4), ("m", 5), ("c", 6), ("m", 7), ("c", 8), ("m", 9), ("c", 10), ("m", 11), ("c", 12)]
    squalene = {n: w for w, n in half} | {25 - n: w for w, n in half}
    ring = {1: 5, 2: 4, 3: 3, 4: 2, 5: 7, 6: 8, 7: 9, 8: 10, 9: 11, 10: 6, 11: 12, 12: 13, 13: 14, 14: 15, 15: 16, 16: 17, 17: 18,
            20: 19, 22: 20, 23: 21, 24: 22, 25: 23, 26: 24}
    out = {n: squalene[s] for n, s in ring.items()}
    return out | dict.fromkeys((18, 19, 21, 27), "m")
