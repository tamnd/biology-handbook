"""Helpers of the figures of M1, Chapter 12. One unit of a canvas is one inch on paper (call inch(c) first).

Mol draws a structure from a short text and push the curved arrow of a pair of electrons, as in F3. his, serine and acid
draw the side chains of a mechanism, load and turned read the coordinates of data/M1/active-sites. In the mechanisms
the enzyme is plum, the substrate series1 and an electron arrow series5."""

import csv
import math
import os
import re

import numpy as np
from bhb.figlib import BACK, Canvas, mol, tint

PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
RED, SUB, ENZ = "series5", "series1", "protein"
OILY, POLAR, PLUS, MINUS = (tint(f"series{k}", 0.5) for k in (1, 2, 3, 4))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "active-sites", "extract")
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
    from bhb.figlib import BACK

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
def wall(c, pts, k=0.8):
    """The body of the enzyme behind a mechanism: a closed smooth outline."""
    c.spline(pts, closed=True, color=tint(ENZ, 0.35), width=0.8, fill=tint(ENZ, k), layer=BACK)


def acid(c, p, r=0.115):
    """The end group of an aspartate as a round chip with its minus sign."""
    c.circle(p, r, fill=MINUS, color=ENZ, width=0.8)
    c.label(p, "-", pos="center")


def his(c, at, r=0.165, plus=False, stem=None, base=ENZ):
    """The ring of a histidine: the nitrogen that meets the substrate on the right, the other one at the lower left
    with its hydrogen. plus=True gives the right one a hydrogen too, and the ring its charge."""
    x, y = at
    p = {n: (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
         for n, a in (("N1", 0), ("C2", 72), ("C3", 144), ("N4", 216), ("C5", 288))}
    if plus:
        c.circle(at, 1.6 * r, fill=tint("series3", 0.72), color=None, layer=BACK)
    p["H4"] = (p["N4"][0] - 0.11, p["N4"][1] - 0.13)
    spec = "; ".join(f"{n} {q[0]:.4f},{q[1]:.4f}" for n, q in p.items())
    rings = "N1-C2 C2=C3 C3-N4 N4-C5 C5=N1 N4-H4"
    if stem:
        spec += f"; C6 {stem[0]},{stem[1]}"
        rings += " C3-C6"
    if plus:
        spec += f"; H1 {p['N1'][0] + 0.19:.4f},{p['N1'][1]:.4f}"
        rings += " N1-H1"
    m = Mol(c, (0, 0), spec, rings=rings, b=1.0, base=base)
    if plus:
        c.label(at, "+", pos="center", color=base)
    return m


# ------------------------------------------------------------------------------------------------ coordinates
def load(entry):
    """The atoms and the chains of an entry: {(chain, number, atom): place}, and the chains as ribbon() takes them."""
    atoms, chains = {}, {}
    with open(os.path.join(DATA, "atoms.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["entry"] == entry:
                atoms[r["chain"], int(r["number"]), r["atom"]] = np.array([float(r[k]) for k in "xyz"])
    with open(os.path.join(DATA, "chains.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["entry"] == entry:
                ch = chains.setdefault(r["chain"], {"name": r["chain"], "first": int(r["number"]), "kind": "",
                                                    "ca": [], "co": []})
                ch["kind"] += r["kind"]
                ch["ca"].append([float(r[k]) for k in "xyz"])
                ch["co"].append([float(r[k]) for k in "uvw"])
    return atoms, list(chains.values())


def facing(middle, front, up):
    """The turn that puts `front` towards the reader as seen from `middle`, and `up` upwards on the page."""
    z = np.asarray(front, float) - middle
    z /= np.linalg.norm(z)
    y = np.asarray(up, float) - (np.asarray(up, float) @ z) * z
    y /= np.linalg.norm(y)
    return np.stack([np.cross(y, z), y, z])


A = 1e-4  # micrometres in an angstrom: the unit of a panel with a ribbon


def fold(c, entry, turn, level=2):
    """The ribbon of an entry after the turn (3 x 3), at true size, with its middle at 0, 0. Gives back the atoms and
    put(place), which takes a place in the crystal to a point of the canvas."""
    atoms, chains = load(entry)
    chains.sort(key=lambda ch: "BAC".index(ch["name"]))
    mid = np.concatenate([np.array(ch["ca"]) for ch in chains]).mean(axis=0)
    for ch in chains:
        ch["ca"] = ((np.array(ch["ca"]) - mid) @ turn.T).tolist()
        ch["co"] = (np.array(ch["co"]) @ turn.T).tolist()
    mol.ribbon(c, {"title": entry, "source": entry, "small": [], "chains": chains}, level=level)
    return atoms, lambda p: (turn @ (np.asarray(p) - mid))[:2] * A


def middle(entry):
    """The middle of the chains of an entry."""
    return np.concatenate([np.array(ch["ca"]) for ch in load(entry)[1]]).mean(axis=0)


BONDS = {
    "HIS": "CA-CB CB-CG CG-ND1 ND1-CE1 CE1-NE2 NE2-CD2 CD2-CG", "ASP": "CA-CB CB-CG CG-OD1 CG-OD2",
    "SER": "CA-CB CB-OG", "GLU": "CA-CB CB-CG CG-CD CD-OE1 CD-OE2",
    "NAG": "C1-C2 C2-C3 C3-C4 C4-C5 C5-O5 O5-C1 C2-N2 N2-C7 C7-O7 C7-C8 C3-O3 C4-O4 C5-C6 C6-O6",
}


def sticks(c, place, kind, color, s=1.0, width=2.6, marks=True, r=1.7):
    """The bonds of a residue as sticks. place(atom) gives a point on the canvas; oxygen and nitrogen get a dot."""
    pairs = [b.split("-") for b in BONDS[kind].split()]
    for u, v in pairs:
        c.spline([place(u), place(v)], color="ink", width=width * s + 1.0, cap="round")
    for u, v in pairs:
        c.spline([place(u), place(v)], color=color, width=width * s, cap="round")
    if marks:
        for n in sorted({x for b in pairs for x in b}):
            if n[0] in "ON":
                c.point(place(n), color="energy" if n[0] == "O" else "dna", r=r * s)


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
